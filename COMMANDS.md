# Docker Commands for the Django Project

## The Issue and Fix

### Problem
Changes you make to the code don't appear after running `docker build` again.

### Why
`docker build` only rebuilds the **image** (a snapshot of the code at build time).
Your old container was still running the previous image, so your browser kept
serving the old code.

### Fix
Every time you change code: rebuild the image, remove the old container, and
start a fresh one from the new image.

```powershell
docker build -t django-docker .
docker rm -f django-app
docker run -d -p 8000:8000 --name django-app django-docker
docker exec django-app python manage.py migrate
```

---

## Docker (plain) commands

### Build the image
```powershell
docker build -t django-docker .          # tag the image "django-docker"
docker build -t django-docker:1.0 .      # tag with a version
```

### Run the container
```powershell
docker run -p 8000:8000 django-docker                                   # foreground (logs shown)
docker run -d -p 8000:8000 --name django-app django-docker              # detached (background)
docker run -d -p 8000:8000 -v django_data:/app/db.sqlite3 --name django-app django-docker  # keep DB in a volume
```

### Manage containers
```powershell
docker ps                              # running containers
docker ps -a                           # all containers (including stopped)
docker stop django-app                 # stop
docker start django-app                # start a stopped container
docker restart django-app              # restart
docker rm -f django-app                # remove container (force)
```

### Logs and exec
```powershell
docker logs django-app                 # see server logs
docker exec django-app python manage.py migrate       # run commands inside the container
docker exec -it django-app sh                        # open a shell inside the container
```

### Images
```powershell
docker images                         # list images
docker image rm django-docker         # delete an image
docker system prune                   # clean up unused containers/images/cache
```

---

## Docker Compose commands

Run all of the following from the project root (where `docker-compose.yml` lives).

```powershell
docker compose up -d                  # build + start containers (detached)
docker compose up -d --build          # rebuild images and start
docker compose build                  # build images only
docker compose ps                     # list running services
docker compose logs -f                # follow all service logs
docker compose logs web               # logs for the "web" service only
docker compose exec web python manage.py migrate   # run a command in the web service
docker compose down                   # stop containers (keeps volumes)
docker compose down -v                # stop and delete volumes (DB data too)
docker compose restart                # restart all services
```

---

## Typical workflow (with code changes)
```powershell
# 1. rebuild with your latest code
docker build -t django-docker .

# 2. stop and remove the old container
docker rm -f django-app

# 3. start the new one
docker run -d -p 8000:8000 --name django-app django-docker

# 4. apply database migrations if you changed models
docker exec django-app python manage.py migrate

# 5. open the app
#    http://localhost:8000/
```

## Tips
- `.dockerignore` keeps `venv`, `db.sqlite3`, `.git`, etc. out of the build
  context (speeds up builds and keeps the image small).
- `db.sqlite3` is NOT copied into the image. Run `migrate` after starting.
- Use a volume (`-v django_data:/app/db.sqlite3`) so your data survives
  container removal.
- Open a browser at http://localhost:8000 to view the app.
