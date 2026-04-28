from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# 🟢 DATABASE (CLOUD READY - SQLITE)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tools.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# 🧱 DATA MODEL (TABLE)
class Tool(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    condition = db.Column(db.String(50), nullable=False)


# 🟢 CREATE TABLE AUTOMATICALLY
with app.app_context():
    db.create_all()


# 🌐 HOME PAGE
@app.route('/')
def home():
    tools = Tool.query.all()
    return render_template('index.html', tools=tools)


# ➕ ADD TOOL
@app.route('/add_tool', methods=['POST'])
def add_tool():
    try:
        name = request.form.get('name')
        quantity = int(request.form.get('quantity'))
        condition = request.form.get('condition')

        new_tool = Tool(name=name, quantity=quantity, condition=condition)

        db.session.add(new_tool)
        db.session.commit()

        return redirect(url_for('home'))

    except Exception as e:
        return f"❌ Error: {str(e)}"


# ❌ DELETE TOOL (BONUS FEATURE)
@app.route('/delete/<int:id>')
def delete(id):
    tool = Tool.query.get(id)
    db.session.delete(tool)
    db.session.commit()
    return redirect(url_for('home'))


# ✏️ UPDATE TOOL (BONUS FEATURE)
@app.route('/update/<int:id>', methods=['POST'])
def update(id):
    tool = Tool.query.get(id)

    tool.name = request.form.get('name')
    tool.quantity = int(request.form.get('quantity'))
    tool.condition = request.form.get('condition')

    db.session.commit()

    return redirect(url_for('home'))


if __name__ == '__main__':
    app.run(debug=True)