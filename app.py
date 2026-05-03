from flask import Flask ,render_template,request,redirect,url_for,flash
from database import get_connection,init_db

app = Flask(__name__)
app.secret_key = "your_secret_key_here"

init_db()

#show all todos 
@app.route("/")
def index():
    conn = get_connection()
    filter_status =request.args.get("status","all")

    if filter_status =="all":
        todos = conn.execute(
            "SELECT * FROM todos ORDER BY created DESC"
        ).fetchall()
    else:
        todos = conn.execute(
            "SELECT * FROM todos WHERE status=? ORDER BY created DESC",
            (filter_status,)
        ).fetchall()
    
    conn.close()
    return render_template("index.html",todos=todos,filter_status=filter_status)


#create todo
@app.route("/add",methods=["POST"])
def add():
    title = request.form.get("title","").strip()
    desc = request.form.get("desc","").strip()

    if not title:
        flash("Title is required!","error")
        return redirect(url_for("index"))
    
    conn = get_connection()
    conn.execute(
        "INSERT INTO todos (title,desc) VALUES (?,?)",(title,desc)

    )
    conn.commit()
    conn.close()

    flash("Todo added successfully","success")
    return redirect(url_for("index"))


#update status

@app.route("/toggle/<int:todo_id>")
def toggle(todo_id):
    conn =get_connection()
    todo = conn.execute(
        "SELECT * FROM todos WHERE id = ?",(todo_id)
    )
    conn.commit()

    conn.close()
    return redirect(url_for("index"))

#edit
@app.route("/edit/<int:todo_id>")
def edit(todo_id):
    conn = get_connection()
    todo =conn.execute(
        "SELECT * FROM todos WHERE id=?",(todo_id)

    ).fetchall()
    conn.close()

    if not todo:
        flash("todo not found!","error")
        return redirect(url_for("index"))

    return render_template("edit.html",todo=todo)


#delete 
@app.route("/delete/<int:todo_id>")
def delete(todo_id):
    conn = get_connection()
    conn.execute("DELETE FROM todos WHERE id=?",(todo_id))
    conn.commit()
    conn.close()

    flash("Todo deleted!","success")
    return redirect(url_for("index"))

if __name__ == '__main__':
    app.run(debug=True )
    

