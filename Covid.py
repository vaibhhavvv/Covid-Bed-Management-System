#COVID BED SLOT BOOKING MANAGEMENT SYSTEM 

 

import sqlite3 

from datetime import datetime 

 

 

 

# Connect to SQLite database 

conn = sqlite3.connect('covid_bed_booking.db') cursor = conn.cursor() 

 

 

def create_tables(): cursor.execute(""" 

CREATE TABLE IF NOT EXISTS Hospital ( 

hospital_id INTEGER PRIMARY KEY AUTOINCREMENT, 

name TEXT, location TEXT, 

total_beds INTEGER, available_beds INTEGER 

); """) 

 

cursor.execute(""" 

CREATE TABLE IF NOT EXISTS Booking ( 

booking_id INTEGER PRIMARY KEY AUTOINCREMENT, 

patient_name TEXT, hospital_id INTEGER, bed_slot INTEGER, booking_time TEXT, 

FOREIGN KEY (hospital_id) REFERENCES Hospital(hospital_id) 

); """) 

 

 

def add_hospital(): 

name = input("Enter hospital name: ") location = input("Enter hospital location: ") 

total_beds = int(input("Enter total number of beds: ")) available_beds = total_beds 

cursor.execute(""" 

INSERT INTO Hospital (name, location, total_beds, available_beds) VALUES (?, ?, ?, ?) 

""", (name, location, total_beds, available_beds)) 
conn.commit() 

print(f"Hospital '{name}' added successfully!") def view_hospitals(): 

cursor.execute("SELECT * FROM Hospital WHERE available_beds > 0") hospitals = cursor.fetchall() 

if not hospitals: 

print("No hospitals with available beds!") return 

for hospital in hospitals: 

print(f"ID: {hospital[0]}, Name: {hospital[1]}, Location: {hospital[2]}, Available Beds: {hospital[4]}") 

 

 

def book_bed(): 

patient_name = input("Enter patient name: ") view_hospitals() 

hospital_id = int(input("Select hospital by ID: ")) cursor.execute("SELECT * FROM Hospital WHERE hospital_id = ? AND 

available_beds > 0", (hospital_id,)) hospital = cursor.fetchone() 

if not hospital: 

print("Selected hospital has no available beds!") return 

bed_slot = hospital[4] cursor.execute(""" 

INSERT INTO Booking (patient_name, hospital_id, bed_slot, booking_time) VALUES (?, ?, ?, ?) 

""", (patient_name, hospital_id, bed_slot, datetime.now())) 

 

# Update available beds in the hospital table cursor.execute(""" 

UPDATE Hospital SET available_beds = available_beds - 1 WHERE hospital_id = ? """, (hospital_id,)) 

conn.commit() 

print(f"Bed booked for {patient_name} at {hospital[1]} successfully!") 

 

 

 

def view_bookings(): 

cursor.execute("SELECT b.booking_id, b.patient_name, h.name, b.bed_slot, b.booking_time FROM Booking b JOIN Hospital h ON b.hospital_id = h.hospital_id") 

bookings = cursor.fetchall() if not bookings: 

print("No bookings found!") 
