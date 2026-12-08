from database.DB_connect import DBConnect
from model import stazione
from model.stazione import Stazione
from model.tratta import Tratta

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_all_stazioni(anno):
        # mi restituisce tutte le stazioni collegate da almeno una tratta fino all'anno selezionato
        cnx = DBConnect.get_connection()
        stazioni = {}
        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT DISTINCT s.id, s.nome, s.localita, s.altitudine, s.binari, s.attiva
                            FROM stazione s, tratta t
                            WHERE t.anno <= %s AND (s.id = t.id_stazione1 OR s.id = t.id_stazione2)
                            ORDER BY s.id """

        cursor.execute(query, (anno,))

        for row in cursor:
            if stazioni.get(row["id"]) is None:
                stazioni[row["id"]] = Stazione(**row)

        cursor.close()
        cnx.close()
        return stazioni

    @staticmethod
    def get_all_tratte(anno):
        """restituisce tutte le tratte ferroviarie inaugurate fino all'anno specificato"""
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT *
                    FROM tratta
                    WHERE anno <= %s """

        cursor.execute(query, (anno,))
        result = []
        for row in cursor:
                t = Tratta(**row)
                result.append(t)

        cursor.close()
        cnx.close()
        return result






