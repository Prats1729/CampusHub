# CampusHub University Management System

## Project Objective

Design and implement a console-based, role-based university management system named CampusHub using Python, Object-Oriented Programming (OOP) principles, Data Structures and Algorithms (DSA), and SQL-based persistent storage, with a scalable architecture that allows future migration to GUI or mobile applications.

## System Description

CampusHub is a centralized system that manages academic and administrative data for a university. The system supports multiple user roles, each with strictly defined permissions, and ensures secure authentication and activity tracking.

The system operates via a menu-driven console interface and interacts with a relational database to store and retrieve data.

## User Roles and Access Control
### Roles

*   Student
*   Faculty
*   Admin
*   SuperHead (highest privilege)

Each role must inherit from a common base user type and must only access features explicitly permitted to that role.

## Functional Requirements
### Authentication

*   Users must log in using a username and password.
*   Passwords must be stored and verified using hashing, not plain text.
*   On successful login, the system must identify the user role and redirect to the appropriate dashboard.

### Student Capabilities

*   View personal profile (read-only)
*   View attendance records
*   View academic results
*   Submit leave requests
*   View leave request status

### Faculty Capabilities

*   View personal profile
*   View assigned subjects
*   View enrolled students
*   Mark and update attendance
*   Upload or update student marks
*   Approve or reject student leave requests

### Admin Capabilities

*   Create, update, and remove student and faculty user accounts
*   View all registered users
*   Generate operational reports

### SuperHead Capabilities

*   Create, update, and remove admin accounts
*   View complete system reports
*   View audit logs
*   Perform system-level actions such as database backup

### Audit Logging

The system must record critical actions including:

*   User login and logout
*   User creation and deletion
*   Attendance updates
*   Marks updates

Each log entry must include:

*   Timestamp
*   User role
*   Action description

Audit logs must only be accessible by SuperHead.

## Data Management

Persistent storage must be implemented using SQL.

The system must maintain tables for:

*   Users
*   Roles
*   Attendance
*   Marks
*   Leave requests
*   Audit logs

## Non-Functional Requirements
### Security

*   No plain-text passwords
*   Role-based authorization enforcement
*   Restricted access to sensitive operations

### Scalability

*   Code must follow modular and object-oriented design
*   Business logic must be independent of UI logic
*   Design should allow future GUI/mobile front-end integration

### Performance

*   Use efficient data structures where applicable
*   Aim for constant-time lookups for authentication and role validation

## Constraints

*   Initial implementation must be console-based
*   Primary language: Python
*   Time allocation: 1–2 hours per day
*   GUI and mobile app implementation are out of scope for the initial phase

## Expected Output

A working, menu-driven console application that:

*   Demonstrates secure authentication
*   Enforces role-based access
*   Persists data using SQL
*   Logs system activities
*   Is suitable for internship and placement evaluation

## Evaluation Criteria

*   Correct implementation of role hierarchy
*   Secure handling of authentication
*   Clean OOP design and modular structure
*   Logical menu navigation
*   Extendability to future interfaces