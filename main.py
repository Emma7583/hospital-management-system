# ============================================
# HOSPITAL MANAGEMENT SYSTEM
# Building Real Projects With Python
# By Emmanuel Owusu Adu
# ============================================

import sqlite3
from datetime import datetime


class HospitalManagementSystem:
    def __init__(self):
        self.connection = sqlite3.connect("hospital.db")
        self.cursor = self.connection.cursor()
        self.create_tables()

    def create_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS patients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                date_of_birth TEXT NOT NULL,
                gender TEXT NOT NULL,
                phone TEXT NOT NULL,
                address TEXT,
                registration_date TEXT NOT NULL
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS doctors (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                specialization TEXT NOT NULL,
                phone TEXT NOT NULL,
                email TEXT,
                department TEXT
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS appointments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_id INTEGER NOT NULL,
                doctor_id INTEGER NOT NULL,
                appointment_date TEXT NOT NULL,
                appointment_time TEXT NOT NULL,
                status TEXT DEFAULT 'Scheduled',
                notes TEXT,
                FOREIGN KEY (patient_id) REFERENCES patients (id),
                FOREIGN KEY (doctor_id) REFERENCES doctors (id)
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS medical_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_id INTEGER NOT NULL,
                doctor_id INTEGER NOT NULL,
                visit_date TEXT NOT NULL,
                diagnosis TEXT NOT NULL,
                treatment TEXT,
                prescription TEXT,
                follow_up_date TEXT,
                FOREIGN KEY (patient_id) REFERENCES patients (id),
                FOREIGN KEY (doctor_id) REFERENCES doctors (id)
            )
        """)

        self.connection.commit()
        print("Hospital database ready.")

    # ============ PATIENT OPERATIONS ============

    def register_patient(self, full_name, date_of_birth, gender, phone, address):
        registration_date = datetime.now().strftime("%Y-%m-%d")
        self.cursor.execute("""
            INSERT INTO patients (full_name, date_of_birth, gender, phone, address, registration_date)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (full_name, date_of_birth, gender, phone, address, registration_date))
        self.connection.commit()
        print(f"Patient registered successfully: {full_name}")

    def view_all_patients(self):
        self.cursor.execute("SELECT * FROM patients ORDER BY full_name")
        patients = self.cursor.fetchall()

        if len(patients) == 0:
            print("No patients registered yet.")
            return

        print("\n===== ALL PATIENTS =====")
        for patient in patients:
            print(f"ID: {patient[0]} | Name: {patient[1]} | DOB: {patient[2]} | Gender: {patient[3]} | Phone: {patient[4]}")

    def search_patient(self, name):
        self.cursor.execute("""
            SELECT * FROM patients WHERE full_name LIKE ?
        """, (f"%{name}%",))
        patients = self.cursor.fetchall()

        if len(patients) == 0:
            print("No patient found with that name.")
            return

        print("\n===== SEARCH RESULTS =====")
        for patient in patients:
            print(f"ID: {patient[0]} | Name: {patient[1]} | DOB: {patient[2]} | Phone: {patient[4]}")

    # ============ DOCTOR OPERATIONS ============

    def add_doctor(self, full_name, specialization, phone, email, department):
        self.cursor.execute("""
            INSERT INTO doctors (full_name, specialization, phone, email, department)
            VALUES (?, ?, ?, ?, ?)
        """, (full_name, specialization, phone, email, department))
        self.connection.commit()
        print(f"Doctor added successfully: Dr. {full_name}")

    def view_all_doctors(self):
        self.cursor.execute("SELECT * FROM doctors ORDER BY full_name")
        doctors = self.cursor.fetchall()

        if len(doctors) == 0:
            print("No doctors registered yet.")
            return

        print("\n===== ALL DOCTORS =====")
        for doctor in doctors:
            print(f"ID: {doctor[0]} | Name: Dr. {doctor[1]} | Specialization: {doctor[2]} | Department: {doctor[5]}")

    # ============ APPOINTMENT OPERATIONS ============

    def book_appointment(self, patient_id, doctor_id, appointment_date, appointment_time, notes=""):
        self.cursor.execute("""
            INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time, notes)
            VALUES (?, ?, ?, ?, ?)
        """, (patient_id, doctor_id, appointment_date, appointment_time, notes))
        self.connection.commit()
        print(f"Appointment booked successfully for {appointment_date} at {appointment_time}")

    def view_appointments(self):
        self.cursor.execute("""
            SELECT
                appointments.id,
                patients.full_name as patient_name,
                doctors.full_name as doctor_name,
                doctors.specialization,
                appointments.appointment_date,
                appointments.appointment_time,
                appointments.status,
                appointments.notes
            FROM appointments
            JOIN patients ON appointments.patient_id = patients.id
            JOIN doctors ON appointments.doctor_id = doctors.id
            ORDER BY appointments.appointment_date DESC
        """)
        appointments = self.cursor.fetchall()

        if len(appointments) == 0:
            print("No appointments found.")
            return

        print("\n===== ALL APPOINTMENTS =====")
        for apt in appointments:
            print(f"ID: {apt[0]} | Patient: {apt[1]} | Doctor: Dr. {apt[2]} ({apt[3]}) | Date: {apt[4]} | Time: {apt[5]} | Status: {apt[6]}")

    def update_appointment_status(self, appointment_id, status):
        self.cursor.execute("""
            UPDATE appointments SET status = ? WHERE id = ?
        """, (status, appointment_id))
        self.connection.commit()
        print(f"Appointment status updated to: {status}")

    # ============ MEDICAL RECORDS OPERATIONS ============

    def add_medical_record(self, patient_id, doctor_id, diagnosis, treatment, prescription, follow_up_date=""):
        visit_date = datetime.now().strftime("%Y-%m-%d")
        self.cursor.execute("""
            INSERT INTO medical_records (patient_id, doctor_id, visit_date, diagnosis, treatment, prescription, follow_up_date)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (patient_id, doctor_id, visit_date, diagnosis, treatment, prescription, follow_up_date))
        self.connection.commit()
        print("Medical record added successfully.")

    def view_patient_medical_history(self, patient_id):
        self.cursor.execute("""
            SELECT
                medical_records.visit_date,
                medical_records.diagnosis,
                medical_records.treatment,
                medical_records.prescription,
                medical_records.follow_up_date,
                doctors.full_name as doctor_name,
                doctors.specialization,
                patients.full_name as patient_name
            FROM medical_records
            JOIN doctors ON medical_records.doctor_id = doctors.id
            JOIN patients ON medical_records.patient_id = patients.id
            WHERE medical_records.patient_id = ?
            ORDER BY medical_records.visit_date DESC
        """, (patient_id,))
        records = self.cursor.fetchall()

        if len(records) == 0:
            print("No medical records found for this patient.")
            return

        print(f"\n===== MEDICAL HISTORY FOR {records[0][7].upper()} =====")
        for record in records:
            print(f"\nVisit Date: {record[0]}")
            print(f"Doctor: Dr. {record[5]} ({record[6]})")
            print(f"Diagnosis: {record[1]}")
            print(f"Treatment: {record[2]}")
            print(f"Prescription: {record[3]}")
            print(f"Follow-up Date: {record[4]}")
            print("-" * 40)

    def close(self):
        self.connection.close()


def main():
    hms = HospitalManagementSystem()

    while True:
        print("\n===== HOSPITAL MANAGEMENT SYSTEM =====")
        print("1. Register New Patient")
        print("2. View All Patients")
        print("3. Search Patient")
        print("4. Add Doctor")
        print("5. View All Doctors")
        print("6. Book Appointment")
        print("7. View All Appointments")
        print("8. Update Appointment Status")
        print("9. Add Medical Record")
        print("10. View Patient Medical History")
        print("11. Quit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            print("\n--- Register New Patient ---")
            full_name = input("Full Name: ")
            date_of_birth = input("Date of Birth (YYYY-MM-DD): ")
            gender = input("Gender (Male/Female/Other): ")
            phone = input("Phone Number: ")
            address = input("Address: ")
            hms.register_patient(full_name, date_of_birth, gender, phone, address)

        elif choice == "2":
            hms.view_all_patients()

        elif choice == "3":
            name = input("Enter patient name to search: ")
            hms.search_patient(name)

        elif choice == "4":
            print("\n--- Add Doctor ---")
            full_name = input("Full Name: ")
            specialization = input("Specialization: ")
            phone = input("Phone Number: ")
            email = input("Email: ")
            department = input("Department: ")
            hms.add_doctor(full_name, specialization, phone, email, department)

        elif choice == "5":
            hms.view_all_doctors()

        elif choice == "6":
            print("\n--- Book Appointment ---")
            hms.view_all_patients()
            patient_id = int(input("Enter Patient ID: "))
            hms.view_all_doctors()
            doctor_id = int(input("Enter Doctor ID: "))
            appointment_date = input("Appointment Date (YYYY-MM-DD): ")
            appointment_time = input("Appointment Time (HH:MM): ")
            notes = input("Notes (optional): ")
            hms.book_appointment(patient_id, doctor_id, appointment_date, appointment_time, notes)

        elif choice == "7":
            hms.view_appointments()

        elif choice == "8":
            hms.view_appointments()
            appointment_id = int(input("Enter Appointment ID: "))
            print("Status options: Scheduled, Completed, Cancelled")
            status = input("Enter new status: ")
            hms.update_appointment_status(appointment_id, status)

        elif choice == "9":
            print("\n--- Add Medical Record ---")
            hms.view_all_patients()
            patient_id = int(input("Enter Patient ID: "))
            hms.view_all_doctors()
            doctor_id = int(input("Enter Doctor ID: "))
            diagnosis = input("Diagnosis: ")
            treatment = input("Treatment: ")
            prescription = input("Prescription: ")
            follow_up_date = input("Follow-up Date (YYYY-MM-DD, optional): ")
            hms.add_medical_record(patient_id, doctor_id, diagnosis, treatment, prescription, follow_up_date)

        elif choice == "10":
            hms.view_all_patients()
            patient_id = int(input("Enter Patient ID: "))
            hms.view_patient_medical_history(patient_id)

        elif choice == "11":
            hms.close()
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please try again.")

main()
