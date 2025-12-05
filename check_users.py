from app import create_app, db
from app.models import User

# 创建应用实例
app = create_app()

# 在应用上下文中检查用户
with app.app_context():
    # 获取所有用户
    users = User.query.all()
    
    if users:
        print("数据库中存在的用户：")
        for user in users:
            print(f"ID: {user.id}, 用户名: {user.username}, 邮箱: {user.email}, 角色: {user.role}")
    else:
        print("数据库中没有用户！")