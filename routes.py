from flask import Flask, redirect, render_template, request, url_for
from models import db, Person

def register_routes(app):
    @app.route('/')
    def index():
        return render_template('index.html')
    # List all people
    @app.route('/people')
    def list_people():
        people = Person.query.all()
        return render_template('people.html', people=people)
    
    # Create a new person
    @app.route('/people/create', methods=['GET', 'POST'])
    def create_person():
        if request.method == 'POST':
            name = request.form.get('name')
            age = request.form.get('age')
            job = request.form.get('job')

            if not name or not age or not job:
                return "All fields are required", 400

            try:
                age = int(age)
            except ValueError:
                return "Age must be a number", 400

            new_person = Person(name=name, age=age, job=job)
            db.session.add(new_person)
            db.session.commit()
            return redirect(url_for('list_people'))
        elif request.method == 'GET':
            return render_template('create_person.html')
        else:
            return "Method not allowed", 405
    
    # View person details
    @app.route('/people/<int:pid>')
    def view_person(pid):
        person = Person.query.get_or_404(pid)
        return render_template('person_detail.html', person=person)
    # Delete a person
    @app.route('/people-delete/<int:pid>', methods=['POST'])
    def delete_person(pid):
        person = Person.query.get_or_404(pid)
        db.session.delete(person)
        db.session.commit()
        return redirect(url_for('list_people'))
    
    # Update a person
    @app.route('/people-update/<int:pid>', methods=['GET', 'POST'])
    def update_person(pid):
        if request.method == 'POST':
            person = Person.query.get_or_404(pid)
            name = request.form.get('name')
            age = request.form.get('age')
            job = request.form.get('job')

            if not name or not age or not job:
                return "All fields are required", 400

            try:
                age = int(age)
            except ValueError:
                return "Age must be a number", 400

            person.name = name
            person.age = age
            person.job = job
            db.session.commit()

            return redirect(url_for('list_people'))
        else:
            person = Person.query.get_or_404(pid)
            return render_template('update_person.html', person=person) 