Online Examination System

A LAN-Based Online Examination System developed using Python, Tkinter, and MySQL. The application provides separate interfaces for Students and Teachers, allowing teachers to manage examinations and students to participate in tests through a desktop application.

The system uses a centralized MySQL database hosted on a central computer. Other computers connected to the same Wi-Fi or Local Area Network (LAN) can access the examination system through the application.

About the Project

The Online Examination System is designed to simplify and digitize the examination process. It provides a centralized platform where teachers can manage tests, questions, and student examination activities, while students can log in, view available examinations, attempt tests, and check their results.

Unlike a traditional web-based examination system, this project is developed entirely using Python's Tkinter library for the graphical user interface. It connects directly to a centralized MySQL database, making it suitable for computer labs, educational institutions, and LAN-based examination environments.

The application can also be packaged into executable (.exe) files, allowing users to run it without separately installing Python or Tkinter.

Key Features

1. Student Interface

Student login and authentication.

Access to available examinations.

View examination details and instructions.

Attempt multiple-choice questions.

Navigate between examination questions.

Select and change answers.

Submit the examination.

View examination results and scores, if enabled.

2. Teacher Interface

Teacher login and authentication.

Teacher dashboard.

Create and manage examinations.

Add, edit, and manage questions.

Manage examination-related information.

View student examination activity.

Monitor examination progress and submissions.

View student results and performance, if enabled.

3. Centralized Database Management

MySQL database hosted on a central computer.

Centralized storage of student, teacher, examination, question, answer, and result information.

Multiple computers can connect to the same database over a LAN.

Examination data is stored centrally rather than separately on each student computer.

4. LAN-Based Connectivity

Designed to work over the same Wi-Fi network or Local Area Network.

One computer acts as the central database host.

Student and teacher computers connect to the central MySQL database.

Supports a shared examination environment within a computer lab or institution.

5. Desktop Application

Developed using Python and Tkinter.

Graphical user interfaces for students and teachers.

Can be packaged into executable files.

Users can run the application without installing Python separately when using the packaged executable.

Technology Stack

Technology

Purpose

Python

Core application development

Tkinter

Graphical User Interface (GUI)

MySQL

Centralized database management

MySQL Connector/Python

Python–MySQL connectivity

PyInstaller

Packaging the application into .exe files

Git & GitHub

Version control and project hosting

System Architecture

The application follows a centralized client-database architecture.

                 SAME WI-FI / LAN NETWORK
                           |
             +-------------+-------------+
             |                           |
       CENTRAL COMPUTER             CLIENT COMPUTERS
             |                           |
       +-------------+          +---------------------+
       | MySQL       |          | Student Application |
       | Database    |<-------->| Tkinter / EXE       |
       +-------------+          +---------------------+
             ^
             |
       +---------------------+
       | Teacher Application |
       | Tkinter / EXE       |
       +---------------------+

How it works:

MySQL Server runs on the central computer.

The central database stores examination-related information.

Teacher and student applications connect to the central database through the LAN.

Teachers manage examinations using the teacher interface.

Students access and attempt examinations using the student interface.

Examination information is stored in the centralized database.

Project Requirements

Software Requirements

Python 3.x (for development).

MySQL Server.

MySQL Workbench (for database management).

Visual Studio Code or another Python IDE.

Python MySQL Connector.

PyInstaller (for generating executable files).

Hardware Requirements

One central computer to host the MySQL database.

Student computers connected to the same Wi-Fi or LAN.

A stable local network connection.

Sufficient memory and storage to run the application.

