@app.route("/profile",methods=["GET","POST"])
def profile():
    if "user_id" not in session:
        return redirect(url_for("login"))
    user_id=session["user_id"]
    con=sqlite3.connect("users.db")
    cur=con.cursor()
    if request.method =="POST":
        username=request.form["username"]
        email=request.form["email"]
        cur.execute("UPDATE users SET username=?, WHERE id=?",
                    (username,email,user_id))
        con.commit()
        flash("profile updated succesfully")
    cur.execute("SELECT usename,email FROM users WHERE id=?",(user_id,))
    user=cur.fetchone()
    con.close()

    return render_template("profile.html",user=user)
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)
