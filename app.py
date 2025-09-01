from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory timetable
timetable = []

# Example classrooms
all_classrooms = ["AMPHI 1 ANNEXE 1", "AMPHI 2 ANNEXE 1", "AMPHI 3 ANNEXE 1", "SALLE 1 ANNEXE 1", "SALLE 2 ANNEXE 1", "SALLE 3 ANNEXE 1", "SALLE 7 ANNEXE 1", "SALLE 8 ANNEXE 1", "SALLE 9 ANNEXE 1"
                  , "SALLE 1 ANNEXE 2", "SALLE 2 ANNEXE 2", "SALLE 3 ANNEXE 2", "SALLE 4 ANNEXE 2", "SALLE 5 ANNEXE 2", "SALLE 6 ANNEXE 2"]

# 2-hour slots
slots = [f"{h}:00 - {h+2}:00" for h in range(8, 20, 2)]

@app.route("/", methods=["GET", "POST"])
def index():
    message = ""
    free_classrooms = []
    selected_date = None
    selected_slot = None

    if request.method == "POST":
        action = request.form.get("action")
        
        if action == "Add":
            professor = request.form.get("professor")
            classroom = request.form.get("classroom")
            slot = request.form.get("slot")
            lecture_date = request.form.get("date")
            
            # Check if classroom is occupied
            occupied = [entry for entry in timetable if entry["classroom"] == classroom and entry["slot"] == slot and entry["date"] == lecture_date]
            if occupied:
                message = f"❌ Classroom {classroom} is already occupied at {slot} on {lecture_date}."
            else:
                timetable.append({
                    "professor": professor,
                    "classroom": classroom,
                    "slot": slot,
                    "date": lecture_date
                })
                message = f"✅ Lecture added: {professor} in {classroom} at {slot} on {lecture_date}."
        
        elif action == "Check":
            selected_date = request.form.get("date")
            selected_slot = request.form.get("slot")
            
            # Get free classrooms
            free_classrooms = [
                c for c in all_classrooms
                if not any(entry["classroom"] == c and entry["slot"] == selected_slot and entry["date"] == selected_date for entry in timetable)
            ]
            
            if free_classrooms:
                message = f"✅ Free classrooms at {selected_slot} on {selected_date}:"
            else:
                message = f"⚠️ No free classrooms at {selected_slot} on {selected_date}."

    return render_template(
        "index.html",
        timetable=timetable,
        slots=slots,
        message=message,
        free_classrooms=free_classrooms,
        all_classrooms=all_classrooms,
        selected_date=selected_date,
        selected_slot=selected_slot
    )

@app.route("/delete/<int:index>", methods=["POST"])
def delete(index):
    if 0 <= index < len(timetable):
        timetable.pop(index)
    return redirect("/")

@app.route("/modify/<int:index>", methods=["GET", "POST"])
def modify(index):
    if 0 <= index < len(timetable):
        entry = timetable[index]
        if request.method == "POST":
            entry["professor"] = request.form.get("professor")
            entry["classroom"] = request.form.get("classroom")
            entry["slot"] = request.form.get("slot")
            entry["date"] = request.form.get("date")
            return redirect("/")
        return render_template("modify.html", entry=entry, index=index, all_classrooms=all_classrooms, slots=slots)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
