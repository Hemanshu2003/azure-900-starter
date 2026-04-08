# 📝 Azure To‑Do Web Application

`Flask` + `Azure App Service` + `Azure MySQL`

A clean, responsive To‑Do web application built using Python (Flask) and deployed on Azure App Service, with data stored securely in Azure Database for MySQL.
The application demonstrates real‑world Azure deployment using the Local Git method.

What this Application will have? 

✔ Add / Delete / Fetch To‑Dos
✔ Store data in Azure Database for MySQL
✔ Deploy to Azure App Service (Web App)
✔ Use Local Git Deployment
✔ Clean UI using Bootstrap
✔ Refresh button after adding To‑Do

## 📁 Project Structure

01-todo-app-using-azure-webapp-mysql-db/
│
├── app.py
├── requirements.txt
├── startup.txt
├── .gitignore
│
├── templates/
    └── index.html

## Step 1: Clone this Repo into your local machine.

## Step 2: Create Azure MySQL Database

```bash
CREATE DATABASE tododb;

USE tododb;

CREATE TABLE todos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL
);
```

## Step 3: Configure Azure Web App


## Step 4: Deploy Using Local Git

```bash

git init
git add .
git commit -m "Initial todo app"

git remote add azure https://<username>@<appname>.scm.azurewebsites.net/<appname>.git
git push azure master
```

