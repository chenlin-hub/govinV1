from app import create_app, db
from app.models import User, InfoCheck, CheckRule

app = create_app()

@app.shell_context_processor
def make_shell_context():
    """创建Flask shell上下文"""
    return {'db': db, 'User': User, 'InfoCheck': InfoCheck, 'CheckRule': CheckRule}

if __name__ == '__main__':
    app.run()