from flask import Flask, render_template, request

app = Flask(__name__)

applications = []

DIRECTIONS = ["Python", "Web-разработка", "Тестирование"]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/result", methods=["POST"])
def result():
    name = request.form.get("username", "").strip()
    age_text = request.form.get("age", "").strip()
    direction = request.form.get("direction", "")
    goal = request.form.get("goal", "").strip()

    form = {"username": name, "age": age_text, "direction": direction, "goal": goal}

    def fail(message):
        return render_template("index.html", error=message, form=form)

    if not name:
        return fail("Введите имя.")
    try:
        age = int(age_text)
    except ValueError:
        return fail("Возраст должен быть числом.")
    if age < 14 or age > 100:
        return fail("Возраст должен быть от 14 до 100 лет.")
    if direction not in DIRECTIONS:
        return fail("Выберите направление из списка.")
    if len(goal) < 5:
        return fail("Цель должна содержать минимум 5 символов.")

    applications.append({
        "name": name,
        "age": age,
        "direction": direction,
        "goal": goal,
    })

    return render_template("result.html", name=name, age=age,
                           direction=direction, goal=goal)


@app.route("/applications")
def show_applications():
    return render_template("applications.html", applications=applications)


if __name__ == "__main__":
    app.run(debug=True)
