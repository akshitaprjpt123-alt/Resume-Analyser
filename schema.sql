CREATE DATABASE IF NOT EXISTS resume_analyzer;

USE resume_analyzer;

CREATE TABLE IF NOT EXISTS admin (

id INT AUTO_INCREMENT PRIMARY KEY,

username VARCHAR(100) UNIQUE,

password VARCHAR(255)

);

INSERT IGNORE INTO admin(username,password)
VALUES('admin','admin123');

CREATE TABLE IF NOT EXISTS applicants(

id INT AUTO_INCREMENT PRIMARY KEY,

name VARCHAR(150),

email VARCHAR(150),

phone VARCHAR(50),

linkedin VARCHAR(255),

github VARCHAR(255),

portfolio VARCHAR(255),

city VARCHAR(100),

state VARCHAR(100),

country VARCHAR(100),

predicted_role VARCHAR(150),

experience_level VARCHAR(100),

resume_score INT,

ats_score INT,

skills TEXT,

recommended_skills TEXT,

created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);

CREATE TABLE IF NOT EXISTS feedback(

id INT AUTO_INCREMENT PRIMARY KEY,

user_name VARCHAR(100),

rating INT,

comments TEXT,

created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);