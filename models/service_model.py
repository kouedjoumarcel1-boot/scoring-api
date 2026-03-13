from database.database import get_connection

class ServiceModel:

    @staticmethod
    def get_all():

        conn=get_connection()
        cursor=conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM services")

        data=cursor.fetchall()

        conn.close()

        return data


    @staticmethod
    def create(name):

        conn=get_connection()
        cursor=conn.cursor()

        cursor.execute(
            "INSERT INTO services(name) VALUES(%s)",
            (name,)
        )

        conn.commit()

        return {"name":name}