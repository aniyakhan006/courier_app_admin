from flask import Flask, render_template, request, redirect, url_for
from models import CourierService, ParcelStatus

app = Flask(__name__)
service = CourierService()

# Sample data
service.register_parcel("SSX101", "Alice", "Bob", 2.5)
service.update_status("SSX101", ParcelStatus.IN_TRANSIT)

service.register_parcel("SSX102", "Charlie", "Diana", 1.2)
service.update_status("SSX102", ParcelStatus.OUT_FOR_DELIVERY)

service.register_parcel("SSX103", "Ethan", "Fiona", 3.0)
service.update_status("SSX103", ParcelStatus.DELIVERED)

service.register_parcel("SSX104", "George", "Hannah", 0.8)

@app.route("/")
def index():
    return render_template("index.html", parcels=service.parcels)

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        pid = request.form["parcel_id"]
        sender = request.form["sender"]
        receiver = request.form["receiver"]
        weight = request.form["weight"]

        try:
            service.register_parcel(pid, sender, receiver, weight)
        except ValueError as e:
            return str(e), 400

        return redirect(url_for("index"))
    return render_template("register.html")

@app.route("/track/<parcel_id>")
def track(parcel_id):
    parcel = service.get_parcel(parcel_id)
    return render_template("track.html", parcel=parcel)

@app.route("/update/<parcel_id>/<status>")
def update(parcel_id, status):
    if status in ParcelStatus._member_names_:
        service.update_status(parcel_id, ParcelStatus[status])
    return redirect(url_for("track", parcel_id=parcel_id))

@app.route("/update_status/<parcel_id>", methods=["POST"])
def update_status(parcel_id):
    new_status = request.form.get("status")
    if new_status in ParcelStatus._member_names_:
        service.update_status(parcel_id, ParcelStatus[new_status])
    return redirect(url_for("track", parcel_id=parcel_id))

@app.route("/parcels")
def parcels():
    query = request.args.get("q", "")
    status = request.args.get("status", "")
    status_filter = ParcelStatus[status] if status in ParcelStatus._member_names_ else None
    results = service.search_parcels(query=query, status=status_filter)
    return render_template("parcels.html", parcels=results, query=query, status=status)

if __name__ == "__main__":
    app.run(debug=True)
