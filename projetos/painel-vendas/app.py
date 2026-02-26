from flask import Flask, render_template, request, redirect, url_for
from models import db, Venda

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# criar banco
with app.app_context():
    db.create_all()

# 🔹 listar vendas
@app.route('/')
def index():
    vendas = Venda.query.all()
    return render_template('index.html', vendas=vendas)

# 🔹 cadastrar venda
@app.route('/nova', methods=['GET', 'POST'])
def nova_venda():
    if request.method == 'POST':
        venda = Venda(
            produto=request.form['produto'],
            valor=float(request.form['valor']),
            quantidade=int(request.form['quantidade']),
            data=request.form['data']
        )
        db.session.add(venda)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('form.html')

# 🔹 deletar
@app.route('/deletar/<int:id>')
def deletar(id):
    venda = Venda.query.get_or_404(id)
    db.session.delete(venda)
    db.session.commit()
    return redirect(url_for('index'))

# 🔹 editar
@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    venda = Venda.query.get_or_404(id)
    if request.method == 'POST':
        venda.produto = request.form['produto']
        venda.valor = float(request.form['valor'])
        venda.quantidade = int(request.form['quantidade'])
        venda.data = request.form['data']
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('form.html', venda=venda)

if __name__ == '__main__':
    app.run(debug=True)