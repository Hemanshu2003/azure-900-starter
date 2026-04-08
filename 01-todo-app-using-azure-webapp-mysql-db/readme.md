# 📝 Azure To‑Do Web Application

`Flask` + `Azure App Service` + `Azure MySQL`

A clean, responsive To‑Do web application built using Python (Flask) and deployed on Azure App Service, with data stored securely in Azure Database for MySQL.
The application demonstrates real‑world Azure deployment using the Local Git method.

What this Application will have? 

✔ Add / Delete / Fetch To‑Dos\
✔ Store data in **Azure Database for MySQL**\
✔ Deploy to **Azure App Service (Web App)**\
✔ Use **Local Git Deployment**\
✔ Clean UI using **Bootstrap**\
✔ Refresh button after adding To‑Do

---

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
 
---

## Step 1: Clone this Repo into your local machine.
```bash 
git clone https://github.com/Hemanshu2003/azure-900-starter.git
cd 01-todo-app-using-azure-webapp-mysql-db
```

---

## Step 2: Create Azure MySQL Database

1. Go to **Azure Portal** →  Azure Database for MySQL servers
2. Create new Flexible Server →  Advance Create
3. Azure MySQL (Flexible Server) Configuration

| Section        | Setting               | Value                                                                                |
| -------------- | --------------------- | ------------------------------------------------------------------------------------ |
| **Basics**     | Compute tier          | Burstable (1–20 vCores) — best for workloads that don’t need continuous full CPU     |
| **Basics**     | Compute size          | Standard\_B1ms (1 vCore, 2 GiB memory, 640 max IOPS)                                 |
| **Basics**     | Storage size          | 32 GiB                                                                               |
| **Basics**     | Subscription          | *(Your subscription)*                                                                |
| **Basics**     | Resource group        | *(Your resource group)*                                                              |
| **Basics**     | Server name           | *(Your server name)*                                                                 |
| **Basics**     | Region                | Central India                                                                        |
| **Basics**     | MySQL version         | 8.0                                                                                  |
| **Basics**     | Authentication method | MySQL authentication only                                                            |
| **Basics**     | Administrator login   | azureadmin                                                                           |
| **Basics**     | Password              | *(Configured during creation — not stored in README)*                                |
| **Networking** | Connectivity method   | Public access (allowed IP addresses) + Private endpoint                              |
| **Networking** | Allow Azure services  | Enabled — “Allow public access from any Azure service within Azure to this server” ✅ |
| **Networking** | Firewall rules        | Added current client IP: `<given IP>`                                           |

4. Once the Server is Created. Goto Resource Manager →  click on your SQL server →  Overview.
5. Open Cloud Shell.
6. Connect to your server and Create Table.

```bash
mysql -h <sql-server-name>.mysql.database.azure.com -u <admin-username> -p
# Enter Admin Password then Run database cmd.
```

```sql
CREATE DATABASE tododb;

USE tododb;

CREATE TABLE todos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL
);
```

---

## Step 3: Configure Azure Web App

1. Go to `App Service` →  Create Web App.
2. Azure App Service – Deployment Details.

| Category | Field | Value |
|---|---|---|
| **Basics** | Subscription | Cloud Delivery Sanbox - DA |
|  | Resource Group | YP_cloud_skill |
|  | Name | hemanshu-todo-app |
| **Publish** | Publish Method | Code |
|  | Runtime Stack | Python 3.10 |
|  | Operating System | Linux |
| **Hosting** | Region | Central India |
|  | Pricing Plan | Basic B1 (100 total ACU, 1.75 GB memory, 1 vCPU) |

3. Click on Default Domain: `hemanshu-todo-app.azurewebsites.net`.

![image-web-app](https://github.com/Hemanshu2003/azure-900-starter/blob/main/01-todo-app-using-azure-webapp-mysql-db/assets/web-app-interface.png)

4. Set Application Settings (Environment variables), add Variable + Apply.

```txt
DB_HOST     = your-mysql-server.mysql.database.azure.com
DB_USER     = youruser
DB_PASSWORD = yourpassword
DB_NAME     = tododb
```

---

## Step 4: Deploy Using Local Git

1. Goto General settings of Web App →  Configuration (preview) →  check box these changes and save.

![image-configuration-preview](https://github.com/Hemanshu2003/azure-900-starter/blob/main/01-todo-app-using-azure-webapp-mysql-db/assets/config-preview-git-local.png)

2. Azure Portal → Web App → Deployment Center
- Source: Local Git
- Save → Copy Git URI
- Open your project terminal →  Push the Code to Azure Web App 

```bash
git init
git add .
git commit -m "Initial todo app"

git remote add azure https://<username>@<appname>.scm.azurewebsites.net/<appname>.git
git push azure master
```
> When you run `git push azure master` you will be asked to enter `username` and `password`.

- Go to Azure Portal → Web App → Deployment Center
- Navigate to `Local Git/ FTPS Credentials`.
- copy `Local Git username` and `Password`

![image-ftps-credentials](https://github.com/Hemanshu2003/azure-900-starter/blob/main/01-todo-app-using-azure-webapp-mysql-db/assets/ftps-credentials.png)

---

✔ Azure builds automatically\
✔ App goes live 🚀 - Reload the webapp changes will be reflected.

![image-ftps-credentials](https://github.com/Hemanshu2003/azure-900-starter/blob/main/01-todo-app-using-azure-webapp-mysql-db/assets/live-app.png)

---

## Contact

For questions, feedback, or support, please email **hemanshu.waghmare@gmail.com**.
> Feel free to modify this template to fit your project's specifics and branding.

### 🚀 Happy Deploying!!

