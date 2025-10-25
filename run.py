from app import create_app, db
from app.models import User, Event

# 创建应用实例
app = create_app()


@app.shell_context_processor
def make_shell_context():
    """为Flask shell添加上下文"""
    return {
        'db': db,
        'User': User,
        'Event': Event
    }


if __name__ == '__main__':
    print("启动Flask开发服务器...")
    print("访问地址: http://localhost:5000")
    print("API文档:")
    print("  - 健康检查: GET /api/health")
    print("  - 用户注册: POST /api/register")
    print("  - 用户登录: POST /api/login")
    print("  - 记录事件: POST /api/events")
    print("  - 获取事件: GET /api/events")
    print("  - 用户信息: GET /api/user/profile")
    print("  - 后台浏览: GET /admin/events")

    app.run(debug=True, host='0.0.0.0', port=5000)