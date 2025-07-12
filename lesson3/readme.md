### Entities
- Users
- Profiles
- Groups
- GroupSubscribers
- Posts
- Comments

### SQL Scripts
```SQL
CREATE DATABASE "social-network"

CREATE TABLE users (
	id SERIAL PRIMARY KEY,
	email VARCHAR(100) UNIQUE NOT NULL,
	password VARCHAR(255) NOT NULL,
	create_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)

CREATE TYPE gender_enum AS ENUM ('male', 'female', 'other');

CREATE TABLE profiles (
	id SERIAL PRIMARY KEY,
	user_id INTEGER REFERENCES users(id),
	birth_date DATE,
	full_name VARCHAR(255),
	gender gender_enum,
	create_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)

CREATE TABLE groups (
	id SERIAL PRIMARY KEY,
	owner_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
	name VARCHAR(255) NOT NULL,
	create_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)

CREATE TABLE group_subscribers (
	user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    group_id INTEGER REFERENCES groups(id) ON DELETE CASCADE,
	create_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	PRIMARY KEY (user_id, group_id)
)

CREATE TABLE posts (
	id SERIAL PRIMARY KEY,
	group_id INTEGER REFERENCES groups(id) ON DELETE CASCADE,
	author_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
	content TEXT NOT NULL,
	create_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)

CREATE TABLE comments (
    id SERIAL PRIMARY KEY,
    post_id INTEGER REFERENCES posts(id) ON DELETE CASCADE,
    author_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### ERD Schema
![ERD Schema](./docs/ERD_Schema.png)
