TRUNCATE TABLE chat_history;
TRUNCATE TABLE learning_progress;
TRUNCATE TABLE users;

DROP TABLE IF EXISTS chat_history;
DROP TABLE IF EXISTS learning_progress;
DROP TABLE IF EXISTS users;


CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE chat_history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    role VARCHAR(20),
    message TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE learning_progress (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    topic VARCHAR(100),
    mode VARCHAR(20),
    score FLOAT DEFAULT 0,
    step INT DEFAULT 1,
    status VARCHAR(20) DEFAULT 'active',
    mastery FLOAT DEFAULT 0,
    is_completed BOOLEAN DEFAULT FALSE,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

SELECT * FROM chat_history;
SELECT * FROM learning_progress;