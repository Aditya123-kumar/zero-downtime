
pipeline {
    agent any

    stages {
        stage('Check Docker') {
            steps {
                bat 'docker version'
                bat 'docker compose version'
            }
        }

        stage('Build Green Image') {
            steps {
                withCredentials([
                    string(
                        credentialsId: 'db-password',
                        variable: 'DB_PASSWORD'
                    )
                ]) {
                    withEnv([
                        'DB_NAME=demoapp',
                        'DB_USER=appuser'
                    ]) {
                        bat 'docker compose -p downtime build green'
                    }
                }
            }
        }

        stage('Deploy Green') {
            steps {
                withCredentials([
                    string(
                        credentialsId: 'db-password',
                        variable: 'DB_PASSWORD'
                    )
                ]) {
                    withEnv([
                        'DB_NAME=demoapp',
                        'DB_USER=appuser'
                    ]) {
                        bat 'docker compose -p downtime up -d --no-deps --no-build green'
                    }
                }
            }
        }
    }
}
