IF OBJECT_ID('dbo.Customers') IS NULL
BEGIN
    CREATE TABLE dbo.Customers (customer_id int PRIMARY KEY CHECK (customer_id > 0));
    CREATE TABLE dbo.Orders (
        invoice_id varchar(6) PRIMARY KEY,
        customer_id int NOT NULL REFERENCES dbo.Customers(customer_id),
        ordered_at datetime2(0) NOT NULL,
        line_count int NOT NULL CHECK (line_count > 0),
        value_units bigint NOT NULL CHECK (value_units > 0)
    );
    CREATE TABLE dbo.PurchaseLines (
        line_id int PRIMARY KEY,
        invoice_id varchar(6) NOT NULL REFERENCES dbo.Orders(invoice_id),
        stock_code nvarchar(64) NOT NULL,
        quantity int NOT NULL CHECK (quantity > 0),
        price_units bigint NOT NULL CHECK (price_units > 0)
    );
    CREATE TABLE dbo.Snapshot (id tinyint PRIMARY KEY CHECK(id = 1), as_of date NOT NULL);
    CREATE INDEX IX_Orders_CustomerDate ON dbo.Orders(customer_id, ordered_at, invoice_id)
        INCLUDE(value_units);
    CREATE INDEX IX_PurchaseLines_Invoice ON dbo.PurchaseLines(invoice_id)
        INCLUDE(quantity, price_units);
END;
