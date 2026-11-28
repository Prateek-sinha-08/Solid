###NOTE
-------------------------------------------------------------------------------------------------
``COMMANDS``
- **uv run fastapi dev app/main.py**
- **docker compose up ps or docker compose up (for all services)**
- 

-------------------------------------------------------------------------------------------------

1. AsyncEngine
Connection manager
Manages connections to PostgreSQL using a connection pool.


2. AsyncSession
Database interaction
Represents a unit of work for executing queries and managing transactions.


3. async_sessionmaker
Session factory
Creates new AsyncSession instances whenever needed.


``
psql managens asyncEnginer -> inside engine you have async_sessionmaker (create sessio) and inside that you've AsyncSession (used by individual req).
``
P.S: an AsyncSession is not safe to share across concurrent tasks. Each request or independent task must get its own session



###### step 3
Principle	Where and how
SRP	logger.py manages logging; config.py manages settings; database.py manages database connectivity and sessions.
OCP	We can extend logging handlers or add new infrastructure capabilities without modifying every module that logs.
LSP	Not directly introduced yet; we'll apply it when creating interchangeable repository implementations.
ISP	Not directly introduced yet; we'll create focused interfaces for orders and payments.
DIP	Configuration and logging are accessed through centralized interfaces; full business-layer dependency inversion comes when we implement repositories and services.