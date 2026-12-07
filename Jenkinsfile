pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Read Config and Provision') {
            steps {
                script {
                    echo "Reading configuration from config.json..."
                    withCredentials([
                        string(credentialsId: 'github-token', variable: 'GITHUB_TOKEN'),
                        string(credentialsId: 'gitlab-token', variable: 'GITLAB_TOKEN'),
                        string(credentialsId: 'bitbucket-token', variable: 'BITBUCKET_TOKEN')
                    ]) {
                        sh "python3 scripts/create_repo.py"
                    }
                }
            }
        }
    }
}