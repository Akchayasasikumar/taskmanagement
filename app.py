from flask import Flask,request,jsonify
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
app=Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False
db=SQLAlchemy(app)
class Task(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(100),nullable=False)
    description=db.Column(db.String(100))
    status=db.Column(db.String(20),default="Pending")
    created_at=db.Column(db.DateTime, default=datetime.utcnow)
    def to_dict(self):
        return {
            "id":self.id,
            "title":self.title,
            "description":self.description,
            "status":self.status,
            "created_at":self.created_at.isoformat()
        }
with app.app_context():
    db.create_all()
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Resource not found'}), 404
#insert task
@app.route("/task",methods=["POST"])
def add_task():
    data=request.json
    if not data or 'title' not in data:
        return jsonify({'error': 'Title is required'}), 400
    task=Task(title=data['title'],description=data['description'])#as default status is pending
    db.session.add(task)
    db.session.commit()
    return jsonify(task.to_dict()),201
#get all tasks
@app.route("/task",methods=["GET"])
def get_task():
    status_filter = request.args.get('status')
    query = Task.query
    if status_filter:
        if status_filter not in ['Pending', 'Completed']:
            return jsonify({'error': 'Invalid status filter. Use "pending" or "completed"'}), 400
        query = query.filter_by(status=status_filter)
    tasks = query.all()
    return jsonify([task.to_dict() for task in tasks]), 200
#delete the task by id
@app.route("/task/<int:id>",methods=["DELETE"])
def delete_task(id):
    task=Task.query.get(id)
    if not task:
        return jsonify({"Message":"Task not found"}),404
    db.session.delete(task)
    db.session.commit()
    return jsonify({"Message":"Task deleted"})
#update by id
@app.route("/task/<int:id>",methods=["PUT"])
def update_task(id):
    task = Task.query.get(id)
    if not task:
        return jsonify({"Message":"Task not found"}), 404
    if task.status=='Completed':
        return jsonify({"Message":"Cannot update a completed task"}), 400
    data = request.json
    if not data or 'status' not in data:
        return jsonify({"Message": 'Status field is required'}), 400
    new_status = data.get('status')
    if new_status not in ['Pending', 'Completed']:
        return jsonify({"Message":"Status must be pending or completed"}), 400
    task.status = new_status
    db.session.commit()
    return jsonify(task.to_dict()), 200
if __name__=='__main__':
    app.run(debug=True)  

    