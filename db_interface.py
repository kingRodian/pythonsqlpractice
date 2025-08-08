#!/usr/bin/python
import sqlite3
import logging
import sys

logger = logging.getLogger(__name__)


class DB_Interface:
    DB_PATH = "TOR_BLOG_DB.db"
    SETUP_SQL = "setup.sql"
    TABLES_ATTRIBUTES = { 
        "User" :
        ["user_ID", "username", "password", "is_admin"],
        "Post" : 
        ["post_ID", "title", "content", "date_posted", "user_ID"],
        "Comment" :
        ["comment_ID", "content", "date_posted", "post_ID", "user_ID"]
    }
    DROP_TABLES = """
    DROP TABLE IF EXISTS User;
    DROP TABLE IF EXISTS Post;
    DROP TABLE IF EXISTS Comment;
    """
    

    def __init__(self):
        try:
            self.conn = sqlite3.connect(DB_Interface.DB_PATH)
            self.cursor = self.conn.cursor()
        except sqlite3.DatabaseError as e:
            logger.error("Could not connect to database:\n{}".format(e))
            sys.exit(1)

    def setup(self):
        logger.info("Running setup script for database tables.")
        # Check whether the tables match what we want
        if self.check_table_attributes():
            logger.info("Tables have the desired attributes.")
        else:
            logger.warning("Tables do not exist or do not have the desired attributes. Remaking...")
            self.cursor.executescript(DB_Interface.DROP_TABLES)
            with open(DB_Interface.SETUP_SQL) as f:
                setupscript = f.read()
                self.cursor.executescript(setupscript)

    def check_table_attributes(self):
        # Check if the tables have all the attributes we want, if not return false
        for tablename, attrlist in DB_Interface.TABLES_ATTRIBUTES.items():
            cols = [i[1] for i in self.cursor.execute("PRAGMA table_info({});".format(tablename))]
            if not all([attr in cols for attr in attrlist]):
                return False
        return True
           