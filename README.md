# Hospital Management System

A command line Hospital Management System built with Python and SQLite. Manages patients, doctors, appointments, and medical records with full data persistence using a relational database.

## Features

### Patient Management

- Register new patients with full details
- View all registered patients
- Search patients by name

### Doctor Management

- Add doctors with specialization and department
- View all doctors

### Appointment Management

- Book appointments linking patients to doctors
- View all appointments with patient and doctor details
- Update appointment status (Scheduled, Completed, Cancelled)

### Medical Records

- Add medical records with diagnosis, treatment, and prescription
- View complete medical history for any patient
- Records linked to both patient and doctor

## How to Run

1. Make sure Python is installed on your computer
1. Open your terminal
1. Navigate to this folder
1. Run the command: python main.py
1. The hospital.db database file will be created automatically

## Technologies Used

- Python 3
- SQLite3 (relational database)
- Object Oriented Programming (OOP)
- SQL JOIN queries for relational data
- datetime module

## Database Schema

- patients - stores patient information
- doctors - stores doctor information
- appointments - links patients to doctors with date and time
- medical_records - stores diagnosis, treatment, and prescription data

## Author

Emmanuel Owusu Adu
Computer Science Graduate | Health Informatics Researcher
Interests: Health Informatics, Information Systems, Information Science
<https://www.linkedin.com/in/emmanuel-owusu-adu-037084341>