# Compose review example

A development setup runs a web service and a database. The browser needs access to the web service, and the web container needs access to the database. On the Compose network the web container connects using the database service name. Publish the web port on the host interface needed by the developer, and keep the database port internal unless the workflow has a documented host connection requirement.

Give the database a clearly named data volume and document reset procedures and which operations delete data. Keep database readiness distinct from container start. If Compose uses a health check before starting the web service, also test application recovery when the database restarts after startup.

In an isolated project, validate the rendered configuration, test startup with an empty volume, confirm the service can handle a restart, and compare exposed ports with the intended setup. Keep the resolved configuration out of shared logs if it contains environment values.
