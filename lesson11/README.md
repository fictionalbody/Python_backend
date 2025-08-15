## ---SCHEMAS---

```sql 
    BEGIN;
    CREATE TABLE tutors (
        id      BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
        name    TEXT NOT NULL,
        CONSTRAINT name_not_empty CHECK (length(trim(name)) > 1)
    );

    CREATE TABLE courses (
        id          BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
        tutor_id    BIGINT NOT NULL,
        title       TEXT   NOT NULL,
        category    TEXT   NOT NULL,
        created_at  TIMESTAMPTZ NOT NULL DEFAULT now(),
        CONSTRAINT title_not_empty CHECK (length(trim(title)) > 1),
        CONSTRAINT category_enum CHECK (
            category IN ('programming','design','marketing','math','music')
        ),
        CONSTRAINT tutor_fk
            FOREIGN KEY (tutor_id) REFERENCES tutors(id) ON DELETE RESTRICT
    );

    CREATE TABLE students (
        id      BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
        name    TEXT NOT NULL,
        CONSTRAINT name_not_empty CHECK (length(trim(name)) > 1)
    );

    CREATE TABLE enrollments (
        id           BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
        student_id   BIGINT NOT NULL,
        course_id    BIGINT NOT NULL,
        enrolled_at  TIMESTAMPTZ NOT NULL DEFAULT now(),
        CONSTRAINT student_fk
            FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
        CONSTRAINT course_fk
            FOREIGN KEY (course_id)  REFERENCES courses(id) ON DELETE CASCADE,
        CONSTRAINT student_course_uk UNIQUE (student_id, course_id)
    );

    COMMIT;

    VACUUM (ANALYZE); 

```

## ---DATA GENERATOR---

```sql 
    BEGIN;

    INSERT INTO tutors (name) SELECT 'Tutor ' || i FROM generate_series(1, 100000) AS i;

    INSERT INTO students (name) SELECT 'Student ' || i FROM generate_series(1, 200000) AS i;

    INSERT INTO courses (tutor_id, title, category, created_at)
    SELECT
        (random() * 99999 + 1)::int,
        'Course ' || i,
        CASE WHEN i % 5 = 0 THEN 'programming'
            WHEN i % 5 = 1 THEN 'design'
            WHEN i % 5 = 2 THEN 'marketing'
            WHEN i % 5 = 3 THEN 'math'
            ELSE 'music' END,
        now() - (random() * interval '90 days')
    FROM generate_series(1, 300000) AS i;

    INSERT INTO enrollments (student_id, course_id, enrolled_at)
    SELECT
        (random() * 199999 + 1)::int,
        (random() * 299999 + 1)::int,
        now() - (random() * interval '30 days')
    FROM generate_series(1, 1000000);
    COMMIT;
```

ERROR:  повторювані значення ключа порушують обмеження унікальності "student_course_uk"
Ключ (student_id, course_id)=(40424, 271809) вже існує. 

ПОМИЛКА:  повторювані значення ключа порушують обмеження унікальності "student_course_uk"
SQL state: 23505
Detail: Ключ (student_id, course_id)=(40424, 271809) вже існує.


## ---MY DATA GENERATOR---
```sql 
    TRUNCATE enrollments, courses, students, tutors RESTART IDENTITY CASCADE;

    INSERT INTO tutors (name)
    SELECT 'Tutor ' || i
    FROM generate_series(1, 100000) AS s(i);

    INSERT INTO students (name)
    SELECT 'Student ' || i
    FROM generate_series(1, 200000) AS s(i);

    INSERT INTO courses (tutor_id, title, category, created_at)
    SELECT
        (random() * 99999 + 1)::bigint,
        'Course ' || i,
        CASE WHEN i % 5 = 0 THEN 'programming'
            WHEN i % 5 = 1 THEN 'design'
            WHEN i % 5 = 2 THEN 'marketing'
            WHEN i % 5 = 3 THEN 'math'
            ELSE 'music' END,
        now() - (random() * interval '90 days')
    FROM generate_series(1, 300000) AS s(i);

    WITH candidates AS (
    SELECT
        (random() * 199999 + 1)::bigint AS student_id,
        (random() * 299999 + 1)::bigint AS course_id,
        now() - (random() * interval '30 days') AS enrolled_at
    FROM generate_series(1, 2000000)
    ),
    dedup AS (
    SELECT DISTINCT ON (student_id, course_id)
            student_id, course_id, enrolled_at
    FROM candidates
    ORDER BY student_id, course_id, enrolled_at DESC
    )
    INSERT INTO enrollments (student_id, course_id, enrolled_at)
    SELECT student_id, course_id, enrolled_at
    FROM dedup
    LIMIT 1000000;
```

## ---QUERIES---
### Baseline Query Performance Measurement (Before Indexing)
```sql 
    EXPLAIN (ANALYZE, BUFFERS, VERBOSE)
    SELECT *
    FROM enrollments
    WHERE enrolled_at > now() - interval '3 days';
```
![alt text](./docs/1.png)

```sql 
    EXPLAIN (ANALYZE, BUFFERS, VERBOSE)
    SELECT tutor_id, COUNT(DISTINCT student_id) c
    FROM enrollments e
    JOIN courses c ON e.course_id = c.id
    GROUP BY tutor_id
    ORDER BY c DESC;
```
[Result](./docs/2.csv)
```sql 
    EXPLAIN (ANALYZE, BUFFERS, VERBOSE)
    SELECT *
    FROM courses
    WHERE LOWER(title) LIKE '%course 10%';
```
[Result](./docs/3.csv)

---
### Create indexes

```sql 
    CREATE INDEX idx_enrollments_enrolled_at
    ON enrollments (enrolled_at);

    CREATE INDEX idx_enrollments_course_student
    ON enrollments (course_id, student_id);

    CREATE INDEX idx_courses_id_tutor
    ON courses (id, tutor_id);

    CREATE EXTENSION IF NOT EXISTS pg_trgm;

    CREATE INDEX idx_courses_title_trgm
    ON courses USING gin (lower(title) gin_trgm_ops);

```
### New Results
![alt text](./docs/4.png)

[Unique students per tutor ](./docs/5.csv)

[Course title search ](./docs/6.csv)