
pipeline {
    agent any

    stages {

        stage('Check Docker') {
            steps {
                bat 'docker version'
                bat 'docker compose version'
            }
        }

        stage('Backup Current Green') {
            steps {
                bat 'docker tag downtime-green:latest downtime-green:rollback'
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

        stage('Verify Green Health') {
            steps {
                bat 'curl.exe --fail --silent --show-error http://localhost:8002/health'
                bat 'curl.exe --fail --silent --show-error http://localhost:8002/employees'
            }
        }
    }

    post {
        failure {
            echo 'Deployment failed! Starting automatic rollback...'

            bat 'docker tag downtime-green:rollback downtime-green:latest'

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

            bat 'curl.exe --fail --silent --show-error http://localhost:8002/health'

            echo 'Rollback completed and Green health verified.'
        }
    }
}
