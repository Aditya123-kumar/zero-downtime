pipeline {
    agent any

    stages {
        stage('Check Docker') {
            steps {
                bat 'docker version'
                bat 'docker compose version'
            }
        }

        stage('Check Database Credentials') {
            steps {
                withCredentials([
                    string(
                        credentialsId: 'db-password',
                        variable: 'DB_PASSWORD'
                    )
                ]) {
                    bat 'if defined DB_PASSWORD (echo Database credential loaded successfully) else (exit /b 1)'
                }
            }
        }
    }
}
