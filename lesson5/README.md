Create app: `uv run manage.py startapp orders`

### A short write-up: what optimization techniques you used and why

I used select_related and prefetch_related to efficiently load related data and avoid the N+1 query problem. select_related is applied for foreign key relationships (like user/author), while prefetch_related is used for many-to-many and reverse relationships (such as tags and likes).
Additionally, I implemented a custom ActiveManager to ensure that only active (non-deleted) objects are returned by default, which simplifies queries and keeps business logic consistent across the project.