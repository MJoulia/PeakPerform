import mysql.connector
from sqlconnection import *
from shemas import *
from datetime import *

class sqldatahandler():
    def getprojectdata(id):
        # Connect to the database
        connection = mysql.connector.connect(**db_config)

        # get project data from database
        if connection.is_connected():
            print("Successfully connected to the database")
            cursor = connection.cursor()
            query = "SELECT * FROM project"
            cursor.execute(query)

        # Fetch all rows
            rows = cursor.fetchall()
           # for row in rows:
               # print(row)
        else : 
            if  mysql.connector.Error:
                return(f"Error: {e}")
    
    # Do some operations (optional, see below)
    
    # Close the cursor and connection
        cursor.close()
        connection.close()
        return rows
    
    def getprojectsimpledata():
        # Connect to the database
        connection = mysql.connector.connect(**db_config)

        # get project data from database
        if connection.is_connected():
            print("Successfully connected to the database")
            cursor = connection.cursor()
            query = """SELECT project_title, project_deadline, project_creation, project_id FROM project
            WHERE archive = 0 """
            cursor.execute(query)

        # Fetch all rows
            rows = cursor.fetchall()
           # for row in rows:
               # print(row)
        else : 
            if  mysql.connector.Error:
                return(f"Error: {er}")
    
    # Do some operations (optional, see below)
    
    # Close the cursor and connection
        cursor.close()
        connection.close()
        return rows
    
    def  addnewproject(project :Project):
           
        connection = mysql.connector.connect(**db_config)
        cursor = connection.cursor()
        

        # Préparer la requête SQL
        sql = """
            INSERT INTO project (project_title, project_description, project_deadline, project_creation, archive)
            VALUES (%s, %s, %s, %s, %s)
        """
           # Vérifiez si le champ project_deadline est un objet datetime
        if isinstance(project.project_deadline, datetime):
            project_deadline = project.project_deadline.date()
        else:
            project_deadline = datetime.strptime(project.project_deadline, '%Y-%m-%d').date()

        # Date actuelle pour project_creation
        project_creation = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        values = (
            project.project_title,
            project.project_description,
            project_deadline,
            project_creation,
            0,
        )

    
        # Exécuter la requête et valider les changements
        
        cursor.execute(sql, values)
        connection.commit()

        # Récupérer l'ID généré automatiquement
        project_id = cursor.lastrowid

        # Fermer le curseur et la connexion
        cursor.close()
        connection.close()
        return project_id
    
    #----------------------------------------------------------------Archive ----------------------
    def get_projects_from_archive():
        # Connect to the database
        connection = mysql.connector.connect(**db_config)

        # get project data from database
        if connection.is_connected():
            print("Successfully connected to the database")
            cursor = connection.cursor()
            query = """SELECT project_title, project_deadline, project_creation, project_id FROM project
            WHERE archive = 1 """
            cursor.execute(query)

        # Fetch all rows
            rows = cursor.fetchall()
           # for row in rows:
               # print(row)
        else : 
            if  mysql.connector.Error:
                return(f"Error: {er}")
    
    # Do some operations (optional, see below)
    
    # Close the cursor and connection
        cursor.close()
        connection.close()
        return rows
    
    def add_project_to_archive(project_id:Project_id):
        connection = mysql.connector.connect(**db_config)
        cursor = connection.cursor()

        sql = """UPDATE project
    SET archive = 1
    WHERE project_id = %s;
        """
    
        values = (project_id.project_id,
        )
        cursor.execute(sql, values)
        connection.commit()
        cursor.close()
        connection.close()
        return project_id
    def remove_project_from_archive(project_id:Project_id):
        connection = mysql.connector.connect(**db_config)
        cursor = connection.cursor()

        sql = """UPDATE project
    SET archive = 0
    WHERE project_id = %s;
        """
    
        values = (project_id.project_id,
        )
        cursor.execute(sql, values)
        connection.commit()
        cursor.close()
        connection.close()
        return project_id
#--------------------------------- Task ------------------------------------------------------------
    def get_tasks(project_id: int):
        connection = mysql.connector.connect(**db_config)
        if connection.is_connected():
            print("Successfully connected to the database")
            cursor = connection.cursor()
            sql = " SELECT * FROM tasks WHERE project_id = %s "
        values = (project_id,)
        cursor.execute(sql, values)
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows
    
    def add_new_task(task_data: newtask):
             
        connection = mysql.connector.connect(**db_config)
        cursor = connection.cursor()

        sql = """
       INSERT INTO tasks (taskname, task_desc, project_id, qualification, workenv, quality, leadtime, capacity, economic, independance, capital)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);

        """
    
        values = (
            task_data.task_title,
            task_data.task_desc,
            task_data.project_id,
            task_data.qualification,
            task_data.workenv,
            task_data.quality,
            task_data.leadtime,
            task_data.capacity,
            task_data.economic,
            task_data.independance,
            task_data.capital
        )
        cursor.execute(sql, values)
        connection.commit()
        task_id = cursor.lastrowid
        cursor.close()
        connection.close()
        return task_id

    def get_task_info(task_id):
        connection = mysql.connector.connect(**db_config)
        if connection.is_connected():
            print("Successfully connected to the database")
            cursor = connection.cursor()
            sql = " SELECT * FROM tasks WHERE task_id = %s "
        values = (task_id,)
        cursor.execute(sql, values)
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows
    def update_effects (new_effects_val:new_effects_val):
        connection = mysql.connector.connect(**db_config)
        cursor = connection.cursor()

        sql = """
    UPDATE tasks
    SET qualification = %s,
        workenv = %s,
        quality = %s,
        leadtime = %s,
        capacity = %s,
        economic = %s,
        independance = %s,
        capital = %s
    WHERE task_id = %s;
        """
    
        values = (
            new_effects_val.qualification,
            new_effects_val.workenv,
            new_effects_val.quality,
            new_effects_val.leadtime,
            new_effects_val.capacity,
            new_effects_val.economic,
            new_effects_val.independance,
            new_effects_val.capital,
            new_effects_val.task_id
        )
        cursor.execute(sql, values)
        connection.commit()
        task_id = cursor.lastrowid
        cursor.close()
        connection.close()
        return task_id
    
    # ----------------------------------------- subtask --------------------------

    def get_subtasks(task_id: int):
        connection = mysql.connector.connect(**db_config)
        if connection.is_connected():
            print("Successfully connected to the database")
            cursor = connection.cursor()
            sql = " SELECT * FROM subtask WHERE task_id = %s "
        values = (task_id,)
        cursor.execute(sql, values)
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows
        

    def add_new_subtask(sub_task:newSubTask):
        connection = mysql.connector.connect(**db_config)
        cursor = connection.cursor()

        sql = """
       INSERT INTO subtask (subtaskname, task_id, subtask_finished )
VALUES (%s, %s, %s);

        """
    
        values = (
            sub_task.subtaskname,
            sub_task.task_id,
            sub_task.subtask_finished,
        )
        cursor.execute(sql, values)
        connection.commit()
        task_id = cursor.lastrowid
        cursor.close()
        connection.close()
        return task_id
    
    def delete_subtask(subtask_id: int):
        connection = mysql.connector.connect(**db_config)
        cursor = connection.cursor()

        sql = """
            DELETE FROM subtask WHERE subtask_id = %s;

        """
        values = (subtask_id,)
        cursor.execute(sql, values)
        connection.commit()
        cursor.close()
        connection.close()
        return True
