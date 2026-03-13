from database.database import get_connection

class ProductModel:

    @staticmethod
    def get_all():

        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM products")

        data = cursor.fetchall()

        conn.close()

        return data


    @staticmethod
    def get_by_id(id):

        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM products WHERE id=%s",(id,))

        data = cursor.fetchone()

        conn.close()

        return data


    @staticmethod
    def create(name,price):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO products(name,price) VALUES(%s,%s)",
            (name,price)
        )

        conn.commit()

        return {"name":name,"price":price}


    @staticmethod
    def update(id,name,price):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "UPDATE products SET name=%s,price=%s WHERE id=%s",
            (name,price,id)
        )

        conn.commit()

        return {"id":id,"name":name,"price":price}


    @staticmethod
    def delete(id):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM products WHERE id=%s",
            (id,)
        )

        conn.commit()

        return {"message":"product deleted"}