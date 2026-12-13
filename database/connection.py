import mysql.connector

from config import (
    DB_HOST,
    DB_PORT,
    DB_NAME,
    DB_USER,
    DB_PASSWORD
)


def create_connection():

    try:

        connection = mysql.connector.connect(
            host=DB_HOST,
            port=DB_PORT,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD
        )

        return connection

    except mysql.connector.Error as error:

        print(
            "Database connection error:",
            error
        )

        return None


def authenticate_user(username, password):

    connection = create_connection()

    if not connection:
        return None

    try:

        cursor = connection.cursor(
            dictionary=True
        )

        query = """
            SELECT
                id,
                username,
                full_name,
                role,
                is_active
            FROM users
            WHERE username = %s
              AND password = %s
            LIMIT 1
        """

        cursor.execute(
            query,
            (username, password)
        )

        user = cursor.fetchone()

        cursor.close()
        connection.close()

        return user

    except mysql.connector.Error as error:

        print(
            "Authentication error:",
            error
        )

        if connection.is_connected():
            connection.close()

        return None
def get_dashboard_statistics():

    connection = create_connection()

    if not connection:
        return None

    try:

        cursor = connection.cursor()

        statistics = {}

        cursor.execute(
            "SELECT COUNT(*) FROM tests"
        )

        statistics["total_tests"] = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COUNT(*) FROM questions"
        )

        statistics["total_questions"] = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COUNT(*) FROM students"
        )

        statistics["total_students"] = cursor.fetchone()[0]

        cursor.execute(
            """
            SELECT COUNT(*)
            FROM tests
            WHERE status = 'ACTIVE'
            """
        )

        statistics["active_exams"] = cursor.fetchone()[0]

        cursor.close()
        connection.close()

        return statistics

    except mysql.connector.Error as error:

        print(
            "Dashboard statistics error:",
            error
        )

        if connection.is_connected():
            connection.close()

        return None

def get_all_tests():

    connection = create_connection()

    if not connection:
        return []

    try:

        cursor = connection.cursor(
            dictionary=True
        )

        query = """
            SELECT
                id,
                title,
                description,
                duration_minutes,
                total_questions,
                total_marks,
                pass_marks,
                status,
                created_at
            FROM tests
            ORDER BY id DESC
        """

        cursor.execute(query)

        tests = cursor.fetchall()

        cursor.close()
        connection.close()

        return tests

    except mysql.connector.Error as error:

        print(
            "Error loading tests:",
            error
        )

        if connection.is_connected():
            connection.close()

        return []

def create_test(
    title,
    description,
    duration_minutes,
    total_questions,
    total_marks,
    pass_marks,
    status,
    created_by
):

    connection = create_connection()

    if not connection:
        return False

    try:

        cursor = connection.cursor()

        query = """
            INSERT INTO tests
            (
                title,
                description,
                duration_minutes,
                total_questions,
                total_marks,
                pass_marks,
                status,
                created_by
            )
            VALUES
            (
                %s,
                %s,
                %s,
                %s,
                %s,
                %s,
                %s,
                %s
            )
        """

        cursor.execute(
            query,
            (
                title,
                description,
                duration_minutes,
                total_questions,
                total_marks,
                pass_marks,
                status,
                created_by
            )
        )

        connection.commit()

        cursor.close()
        connection.close()

        return True

    except mysql.connector.Error as error:

        print(
            "Error creating test:",
            error
        )

        if connection.is_connected():
            connection.rollback()
            connection.close()

        return False