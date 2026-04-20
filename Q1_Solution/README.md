## Q1 Schema Explanation

### 1. "A customer can have multiple orders"
*   **How it's answered:** By creating a One-to-Many (1:N) relationship between the `Customer` and `Order` tables.
*   **Implementation:** The `Order` table contains a `customer_id` Foreign Key.

### 2. "each order may contain multiple products"
*   **How it's answered:** By creating a Many-to-Many (N:M) relationship between `Order` and `Product` tables using the `OrderItem` junction table. 

### 3. "every product belongs to one category"
*   **How it's answered:** By creating a One-to-Many (1:N) relationship between `Category` and `Product`. The `category_id` is stored on the `Product` table.
