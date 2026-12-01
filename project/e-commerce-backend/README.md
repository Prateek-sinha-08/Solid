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


![image](image/README/image.png)


Important transaction decision: repositories will not call commit() or rollback().

Why? A purchase involves three related changes:
1. Deduct the user's wallet balance.
2. Mark the order as paid.
3. Insert the payment record.
These must succeed or fail together. The service layer will own that transaction boundary in our next step.

Repositories only add, retrieve, and delete database objects.


### Repo layer SOLID
7. Exactly where are we applying SOLID?
Principle	Implementation	Why it matters
S — Single Responsibility |	Separate User, Order, and Payment repositories	| Each repository handles one type of database operation.
O — Open/Closed	Interfaces | allow additional implementations	| We can add an in-memory or alternative database repository without changing service logic.
L — Liskov Substitution | SQLAlchemy repositories(repo layer) implement their interfaces	| Any implementation should honour the same method contracts and expected behaviour.
I — Interface Segregation| 	Three focused interfaces |	User operations don't force a repository to implement payment or order operations.
D — Dependency Inversion |	Services will depend on repository interfaces |	High-level business logic won't depend on SQLAlchemy implementation details.


8. Important rules before moving on
- Repository methods do not call commit() or rollback().
- All repositories used in one business operation share one session.
- Wallet deductions and payment creation must happen in one transaction.
- SELECT FOR UPDATE requires a transaction; our service will manage it.
- For purchases, we will lock the user row before checking and deducting the balance. This prevents concurrent requests from spending the same wallet funds.
- The service will verify that the order belongs to the requesting user.
- A payment record is created only for the full order amount.

NOTE - One implementation detail: get_by_id_for_update() locks the selected database row, but the service must keep the transaction open until all purchase changes are committed or rolled back. The lock is not a permanent lock.


## INtroducing service layer
![1795964246830](image/README/1795964246830.png)


## all services added and connected
11. How are we applying all five SOLID principles?
Principle	Where we apply it	Practical benefit
S — SRP	Separate UserService, OrderService, PaymentService, repositories and Unit of Work	Each class has a focused responsibility.
O — OCP	Service depends on repository and Unit of Work contracts	We can add alternative storage implementations without rewriting business rules.
L — LSP	SQLAlchemy implementations honour repository contracts	An alternative repository should preserve the same expected behaviour.
I — ISP	Separate UserRepository, OrderRepository and PaymentRepository	Classes only depend on the operations they need.
D — DIP	Services depend on UnitOfWork and repository abstractions	Business rules don't depend directly on SQLAlchemy.

The most important principle demonstrated here is DIP.

Our PaymentService does not know:
- How SQL queries are written.
- How PostgreSQL connections are established.
- How SQLAlchemy sessions are created.
- How a database transaction is committed internally.
It only knows the business operation and the abstractions it needs.

That's the separation we want in a maintainable backend