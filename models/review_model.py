from database.database import get_connection

class ReviewModel:

    @staticmethod
    def get_reviews(resource_type,resource_id):

        conn=get_connection()
        cursor=conn.cursor(dictionary=True)

        cursor.execute(
        "SELECT * FROM reviews WHERE resource_type=%s AND resource_id=%s",
        (resource_type,resource_id)
        )

        data=cursor.fetchall()

        conn.close()

        return data


    @staticmethod
    def create(resource_type,resource_id,rating,comment):

        conn=get_connection()
        cursor=conn.cursor()

        cursor.execute(
        """INSERT INTO reviews(resource_type,resource_id,rating,comment)
        VALUES(%s,%s,%s,%s)""",
        (resource_type,resource_id,rating,comment)
        )

        conn.commit()

        return {"message":"review added"}