import pymysql

# 1. QUAN TRỌNG NHẤT: Phải cài đặt pymysql giả lập làm MySQLdb ĐẦU TIÊN
pymysql.install_as_MySQLdb()

# 2. Sau khi giả lập xong, mới được phép import MySQLdb
import MySQLdb

# 3. Hack version để lừa Django nhận diện thư viện client (sửa lỗi mysqlclient 2.2.1)
if hasattr(MySQLdb, 'version_info'):
    MySQLdb.version_info = (2, 2, 1, 'final', 0)

# 4. Hack bỏ qua kiểm tra version của MariaDB Server (sửa lỗi MariaDB 10.6 required)
from django.db.backends.mysql.base import DatabaseWrapper
DatabaseWrapper.check_database_version_supported = lambda self: None

# 5. Tắt tính năng RETURNING (sửa lỗi Syntax error 1064)
from django.db.backends.mysql.features import DatabaseFeatures
DatabaseFeatures.can_return_columns_from_insert = False