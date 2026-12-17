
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
                        // Deploy new Green version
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

                        // Verify Green health with retries
                        bat 'curl.exe --retry 10 --retry-delay 2 --retry-connrefused --retry-all-errors --fail --silent --show-error http://localhost:8002/health'

                        // Verify PostgreSQL connectivity
                        bat 'curl.exe --retry 10 --retry-delay 2 --retry-connrefused --retry-all-errors --fail --silent --show-error http://localhost:8002/employees'

                        echo 'Green deployment successful!'

                    } catch (err) {

                        echo 'Green deployment failed! Starting automatic rollback...'

                        // Restore previous image
                        bat 'docker tag downtime-green:rollback downtime-green:latest'

                        // Recreate Green using previous image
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

                        // Verify rollback health with retries
                        bat 'curl.exe --retry 10 --retry-delay 2 --retry-connrefused --retry-all-errors --fail --silent --show-error http://localhost:8002/health'

                        // Verify database connectivity after rollback
                        bat 'curl.exe --retry 10 --retry-delay 2 --retry-connrefused --retry-all-errors --fail --silent --show-error http://localhost:8002/employees'

                        echo 'Rollback successful. Previous Green version is healthy.'

                        throw err
                    }
                }
            }
        }
    }
}
