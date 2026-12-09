CREATE FUNCTION execute_table_operations()
RETURNS VOID AS $$
DECLARE
    stmt TEXT;
BEGIN
    -- 1. Create the table
    stmt := 'CREATE TABLE test_table (id INT PRIMARY KEY, name VARCHAR(50), value INT)';
    EXECUTE stmt;

    -- 2. Insert data
    stmt := 'INSERT INTO test_table (id, name, value) VALUES (1, ''Alice'', 100)';
    EXECUTE stmt;

    stmt := 'INSERT INTO test_table (id, name, value) VALUES (2, ''Bob'', 200)';
    EXECUTE stmt;

    -- 3. Drop the table
    stmt := 'DROP TABLE test_table';
    EXECUTE stmt;
END;
$$ LANGUAGE plpgsql;
