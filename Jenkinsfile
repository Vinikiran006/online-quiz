pipeline {
    agent any

    environment {
        IMAGE_NAME = "online-quiz-app"
        CONTAINER_NAME = "quiz-container"
        PORT = "5000"
    }

    stages {

        stage('1 - Clone Repository') {
            steps {
                echo '📥 Cloning the repository from GitHub...'
                git branch: 'main',
                    url: 'https://github.com/YOUR_USERNAME/online-quiz.git'
            }
        }

        stage('2 - Build Docker Image') {
            steps {
                echo '🐳 Building Docker image...'
                sh 'docker build -t ${IMAGE_NAME}:latest .'
                echo '✅ Docker image built successfully!'
            }
        }

        stage('3 - Stop Old Container') {
            steps {
                echo '🛑 Stopping and removing old container (if any)...'
                sh '''
                    docker stop ${CONTAINER_NAME} || true
                    docker rm ${CONTAINER_NAME} || true
                '''
            }
        }

        stage('4 - Run New Container') {
            steps {
                echo '🚀 Starting new container...'
                sh '''
                    docker run -d \
                        --name ${CONTAINER_NAME} \
                        -p ${PORT}:5000 \
                        --restart unless-stopped \
                        ${IMAGE_NAME}:latest
                '''
                echo '✅ Container started on port ${PORT}'
            }
        }

        stage('5 - Verify Deployment') {
            steps {
                echo '🔍 Verifying app is running...'
                sh 'sleep 3'
                sh 'docker ps | grep ${CONTAINER_NAME}'
                echo '✅ App is live at http://localhost:${PORT}'
            }
        }
    }

    post {
        success {
            echo '🎉 Pipeline completed successfully! App is deployed.'
        }
        failure {
            echo '❌ Pipeline failed. Check the logs above.'
        }
        always {
            echo '🔔 Pipeline finished. Check Jenkins dashboard for details.'
        }
    }
}
