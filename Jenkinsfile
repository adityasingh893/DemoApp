pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Code checked out from SCM.'
                sh 'ls -la'
            }
        }

        stage('Install dependencies') {
            steps {
                sh 'python3 -m venv .venv'
                sh '. .venv/bin/activate && pip install --upgrade pip && pip install -r requirements.txt'
            }
        }

        stage('Run tests') {
            steps {
                sh '. .venv/bin/activate && pytest -v'
            }
        }

        stage('Build Docker image') {
            steps {
                sh 'docker build -t calculator-api:${BUILD_NUMBER} .'
            }
        }
    }

    post {
        success {
            echo 'Pipeline passed: tests green and image built.'
        }
        failure {
            echo 'Pipeline failed. Check the console output above.'
        }
        always {
            sh 'rm -rf .venv'
        }
    }
}
