from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_stazioni(anno):
        """
        Restituisce tutte le escursioni
        :return: un dizionario di tutte le Escursioni
        """
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """SELECT s.id, s.nome, s.localita, s.altitudine , s.binari , s.attiva
                   FROM stazione s, tratta t
                   WHERE (s.id = t.id_stazione1 or s.id = t.id_stazione2) and t.anno <=%s"""
        try:
            cursor.execute(query,(anno,))
            for row in cursor:
                 stazione = Stazione(**row)
                 result.append(stazione)
        except Exception as e:
            print(f"Errore durante la query get_stazioni: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_tratte(anno):
        """
        Restituisce tutte le escursioni
        :return: un dizionario di tutte le Escursioni
        """
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """SELECT id, id_stazione1 , id_stazione2 ,distanza , tipo , durata , anno
                      FROM tratta 
                      WHERE anno <=%s"""
        try:
            cursor.execute(query,(anno,))
            for row in cursor:
                tratta = Tratta(**row)
                result.append(tratta)
        except Exception as e:
            print(f"Errore durante la query get_stazioni: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result


