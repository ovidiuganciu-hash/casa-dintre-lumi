# No backend in version 3.0

The game runs completely on the family's device, so there is no server to build, pay for or secure.

A server would make sense for selling digital activation codes, moving progress between devices, distributing episodes or collecting opt-in playtest statistics. A small Spring Boot service with PostgreSQL would be enough. It should keep answers and activation codes on the server, because anything inside the app can be read by the user. Ask for privacy advice before storing anything about a family.
