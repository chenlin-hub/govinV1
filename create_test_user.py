from app import create_app, db
from app.models import User

# 创建应用实例
app = create_app()

# 在应用上下文中创建测试用户
with app.app_context():
    # 检查是否已存在该用户
    existing_user = User.query.filter_by(username='admin').first()
    if not existing_user:
        # 创建管理员用户
        admin_user = User(username='admin', email='admin@example.com', role='admin')
        admin_user.password = 'admin123'  # 设置密码
        
        # 创建普通用户
        user = User(username='user', email='user@example.com', role='user')
        user.password = 'user123'  # 设置密码
        
        # 添加到数据库并提交
        db.session.add(admin_user)
        db.session.add(user)
        db.session.commit()
        
        print("测试用户创建成功！")
        print("管理员用户: 用户名=admin, 密码=admin123")
        print("普通用户: 用户名=user, 密码=user123")
    else:
        print("测试用户已存在！")