## Docker Compose
[Docker Compose](https://www.baeldung.com/ops/docker-compose) is an extra tool available to you to simplify the process of starting and stopping containerized applications.  It's primary purpose is to coordinate starting and running multiple containers at the same time (for example: Nginx, Postgres, and Django), but it is also pretty handy even with just a single container.

To get started, you'll have to define a `docker-compose.yml` file.  Just like a `Dockerfile`, a `docker-compose.yml` describes the infrastructure of your application.  Here's an example we'll use to get a postgres database up:

```yaml
version: '3'
services:
  db:
    image: postgres:15
    environment:
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=postgres
      - POSTGRES_DB=pokedex_db
    ports:
      - '5454:5432'
    volumes: 
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

The important section is `services`.  `services` will contain a description of the container(s) you want to run.  In this case we have a single service `db` (this name is arbitrary).  The `image` field says that we want a postgres:15 image.  This is just like saying `FROM postgres:15` in a Dockerfile.  If we want to pass in any environment variables, we simply list them under `environment`.  Port mapping happens under `ports` (a request to 5454 on the host machine will be forwarded to 5432 in the container).  Lastly, `volumes` says that we want to persist data on the host machine and make it available to the container.  This allows us to create and populate a database, kill and restart the container, and preserve our data.

It's a quirk of docker compose, but if one of your services creates a volume, you have to list it specifically (as you can see at the bottom of the `docker-compose.yml`).

You don't need to become an expert in docker compose, and once you do it a few times, you should start to get the hang of it. 

To run the application you've just described, all you need is:
```bash
docker compose up -d
```

And when you're done:
```bash
docker compose down -v
```
As long as you run those commands at the same level as your `docker-compose.yml` file.