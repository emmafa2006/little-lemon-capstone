# Use PyMySQL as MySQLdb replacement if you don't want to compile mysqlclient
try:
    import pymysql
    pymysql.install_as_MySQLdb()
except Exception:
    # If PyMySQL isn't installed or you are using mysqlclient, this can fail safely.
    pass
