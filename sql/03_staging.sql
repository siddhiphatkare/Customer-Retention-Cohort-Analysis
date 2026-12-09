CREATE TABLE #Customers (customer_id int PRIMARY KEY);
CREATE TABLE #Orders (
    invoice_id varchar(6) PRIMARY KEY, customer_id int NOT NULL, ordered_at datetime2(0) NOT NULL,
    line_count int NOT NULL, value_units bigint NOT NULL
);
CREATE TABLE #PurchaseLines (
    line_id int PRIMARY KEY, invoice_id varchar(6) NOT NULL, stock_code nvarchar(64) NOT NULL,
    quantity int NOT NULL, price_units bigint NOT NULL
);
CREATE TABLE #Snapshot (as_of date NOT NULL);
