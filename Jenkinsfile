pipeline {
    agent any

    options {
        disableConcurrentBuilds()
    }

    stages {
        stage('Check Docker') {
            steps {
                bat 'docker version'
                bat 'docker compose version'
            }
        }

        stage('Backup Current Green') {
            steps {
                bat 'docker image inspect downtime-green:latest'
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

        stage('Deploy and Verify Green') {
            steps {
                script {
                    try {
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
                                bat 'docker compose -p downtime up -d --no-deps --no-build --force-recreate green'
                            }
                        }

                        bat 'curl.exe --fail --silent --show-error http://localhost:8002/health'
                        bat 'curl.exe --fail --silent --show-error http://localhost:8002/employees'

                    } catch (err) {
                        echo 'Green deployment failed! Starting automatic rollback...'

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
                                bat 'docker compose -p downtime up -d --no-deps --no-build --force-recreate green'
                            }
                        }

                        bat 'curl.exe --fail --silent --show-error http://localhost:8002/health'
                        bat 'curl.exe --fail --silent --show-error http://localhost:8002/employees'

                        echo 'Rollback successful. Previous Green version is healthy.'

                        throw err
                    }
                }
            }
        }
    }
}
