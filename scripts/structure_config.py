# scripts/structure_config.py

STRUCTURES = {
    "TERRAFORM": {
        "folders": [
            "modules/vpc", "modules/eks", "modules/rds", "modules/iam",
            "environments/dev", "environments/qa", "environments/uat", "environments/prod",
            "backend"
        ],
        "files": [
            # Root Level
            "main.tf", "variables.tf", "outputs.tf", "versions.tf", 
            "terraform.tfvars", "README.md", ".gitignore",
            
            # Backend Configs
            "backend/dev.hcl", "backend/qa.hcl", "backend/uat.hcl", "backend/prod.hcl",
            
            # Modules
            "modules/vpc/main.tf", "modules/vpc/variables.tf", "modules/vpc/outputs.tf",
            "modules/eks/main.tf", "modules/eks/variables.tf", "modules/eks/outputs.tf",
            "modules/rds/main.tf", "modules/rds/variables.tf", "modules/rds/outputs.tf",
            "modules/iam/main.tf", "modules/iam/variables.tf", "modules/iam/outputs.tf",
            
            # Environments
            "environments/dev/main.tf", "environments/dev/variables.tf", "environments/dev/terraform.tfvars",
            "environments/qa/main.tf", "environments/qa/variables.tf", "environments/qa/terraform.tfvars",
            "environments/uat/main.tf", "environments/uat/variables.tf", "environments/uat/terraform.tfvars",
            "environments/prod/main.tf", "environments/prod/variables.tf", "environments/prod/terraform.tfvars"
        ]
    },
    
    "ANSIBLE": {
        "folders": [
            "playbooks", "group_vars", "host_vars",
            
            # Roles Folders
            "roles/common/tasks", "roles/common/handlers", "roles/common/templates", "roles/common/vars", "roles/common/defaults", "roles/common/meta", "roles/common/files",
            "roles/webserver/tasks", "roles/webserver/handlers", "roles/webserver/templates", "roles/webserver/vars", "roles/webserver/defaults", "roles/webserver/meta", "roles/webserver/files",
            "roles/database/tasks", "roles/database/handlers", "roles/database/templates", "roles/database/vars", "roles/database/defaults", "roles/database/meta", "roles/database/files",
            
            # Inventories Folders
            "inventories/dev/group_vars", "inventories/dev/host_vars",
            "inventories/qa", "inventories/uat",
            "inventories/prod/group_vars", "inventories/prod/host_vars"
        ],
        "files": [
            # Root Level
            "ansible.cfg", "requirements.yml", "README.md", ".gitignore", "site.yml",
            
            # Inventories Files
            "inventories/dev/hosts", "inventories/qa/hosts", "inventories/uat/hosts", "inventories/prod/hosts",
            "inventories/dev/group_vars/all.yml", "inventories/prod/group_vars/all.yml",
            
            # Group/Host Vars
            "group_vars/all.yml", "group_vars/webservers.yml", "group_vars/dbservers.yml", "host_vars/example-host.yml",
            
            # Common Role Files
            "roles/common/tasks/main.yml", "roles/common/handlers/main.yml", "roles/common/vars/main.yml", "roles/common/defaults/main.yml", "roles/common/meta/main.yml",
            
            # Webserver Role Files
            "roles/webserver/tasks/main.yml", "roles/webserver/handlers/main.yml", "roles/webserver/vars/main.yml", "roles/webserver/defaults/main.yml", "roles/webserver/meta/main.yml",
            
            # Database Role Files
            "roles/database/tasks/main.yml", "roles/database/handlers/main.yml", "roles/database/vars/main.yml", "roles/database/defaults/main.yml", "roles/database/meta/main.yml",
            
            # Playbooks
            "playbooks/deploy-webserver.yml", "playbooks/deploy-database.yml", "playbooks/rollback.yml"
        ]
    }
}