# Guard the boundary

Distrust what comes from outside, once, where it enters. Trust it after that.

- Outside is: users, files, the network, the environment, other services, stored data written by an older version.
- Parse input into a typed value at the edge, and reject it there with a clear error.
- Inside, do not check again. A second check hides which one is the real one.
- Keep frameworks and vendor types in the adapter. Business rules are plain code that a test can call directly.
- Handle an error where something can be done about it. Everywhere else, pass it on with context.
