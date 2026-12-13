
CREATE TABLE IF NOT EXISTS books (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    number VARCHAR(50) UNIQUE NOT NULL,
    category VARCHAR(100) NOT NULL,
    date_received DATE NOT NULL,
    building VARCHAR(100) NOT NULL,
    location VARCHAR(255) NOT NULL
);
