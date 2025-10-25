import os
import sys
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from config import Config

# 添加项目根目录到 Python 路径
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
# print(project_root)
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# 创建扩展实例
db = SQLAlchemy()
migrate = Migrate()
jwt = JWTManager()

def create_app(config_class=Config):
    """
    应用工厂函数
    """
    # app = Flask(__name__)
    app = Flask(__name__, template_folder='../templates')
    app.config.from_object(config_class)

    # 初始化扩展
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    # 注册蓝图
    from app.routes import main_bp
    app.register_blueprint(main_bp)
    # 创建数据库表（开发环境）
    with app.app_context():
        db.create_all()

    return app