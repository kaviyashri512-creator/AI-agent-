-- SQLite schema (created automatically by SQLAlchemy; reference copy)
CREATE TABLE users(id INTEGER PRIMARY KEY,name TEXT,email TEXT UNIQUE,password_hash TEXT,role TEXT);
CREATE TABLE courses(id INTEGER PRIMARY KEY,title TEXT,description TEXT,level TEXT);
CREATE TABLE modules(id INTEGER PRIMARY KEY,course_id INTEGER REFERENCES courses(id),title TEXT,description TEXT,position INTEGER);
CREATE TABLE lessons(id INTEGER PRIMARY KEY,module_id INTEGER REFERENCES modules(id),title TEXT,objectives TEXT,theory TEXT,practical TEXT,example TEXT,activity TEXT,task TEXT,video_url TEXT,position INTEGER);
CREATE TABLE enrollments(id INTEGER PRIMARY KEY,user_id INTEGER REFERENCES users(id),course_id INTEGER REFERENCES courses(id));
CREATE TABLE workflows(id INTEGER PRIMARY KEY,title TEXT,description TEXT,structure TEXT,instructions TEXT,n8n_webhook_path TEXT,lesson_id INTEGER REFERENCES lessons(id));
CREATE TABLE workflow_runs(id INTEGER PRIMARY KEY,user_id INTEGER,workflow_id INTEGER,flow_id TEXT,input_text TEXT,output_text TEXT,status TEXT,created_at DATETIME);
CREATE TABLE assignments(id INTEGER PRIMARY KEY,title TEXT,description TEXT,difficulty TEXT,workflow_id INTEGER);
CREATE TABLE submissions(id INTEGER PRIMARY KEY,user_id INTEGER,assignment_id INTEGER,evidence TEXT,status TEXT,marks REAL,feedback TEXT,created_at DATETIME);
CREATE TABLE quiz_questions(id INTEGER PRIMARY KEY,module_id INTEGER,question TEXT,options TEXT,answer_index INTEGER,difficulty TEXT);
CREATE TABLE quiz_results(id INTEGER PRIMARY KEY,user_id INTEGER,module_id INTEGER,score REAL,total INTEGER,created_at DATETIME);
CREATE TABLE progress(id INTEGER PRIMARY KEY,user_id INTEGER,lesson_id INTEGER,completed BOOLEAN);
CREATE TABLE certificates(id INTEGER PRIMARY KEY,user_id INTEGER,course_id INTEGER,certificate_uid TEXT UNIQUE,issued_on TEXT);
