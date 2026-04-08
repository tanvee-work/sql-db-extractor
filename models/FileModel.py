from config.db import db_conn

class FileModel:

    @staticmethod
    def get_all_files():
        conn = db_conn()
        cursor = conn.cursor()
        cursor.execute("""SELECT id, file_name, file_type,
                        OCTET_LENGTH(file_data), upload_time FROM files""")
        files = cursor.fetchall()
        cursor.close()
        conn.close()
        return files

    @staticmethod
    def get_file(file_id):
        conn = db_conn()
        cursor = conn.cursor()
        cursor.execute("SELECT file_name, file_type, file_data FROM files WHERE id=%s", (file_id,))
        file = cursor.fetchone()
        cursor.close()
        conn.close()
        return file

    @staticmethod
    def upload_file(name, f_type, data):
        conn = db_conn()
        cursor = conn.cursor()
        sql = "INSERT INTO files (file_name, file_type, file_data) VALUES (%s, %s, %s)"
        cursor.execute(sql, (name, f_type, data))
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def delete_file(file_id):
        conn = db_conn()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM files WHERE id=%s", (file_id,))
        conn.commit()
        cursor.close()
        conn.close()
        
    @staticmethod
    def delete_multiple(ids):
        if not ids:
            return
        conn = db_conn()
        cursor = conn.cursor()

        q = "DELETE FROM files WHERE id IN (%s)" % ",".join(["%s"]*len(ids))
        cursor.execute(q, ids)

        conn.commit()
        cursor.close()
        conn.close() 