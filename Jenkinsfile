pipeline {
    agent any
    
    parameters {
        string(name: 'STUDENT_NAME', defaultValue: 'Ваше ФИО', description: 'ФИО студента')
        choice(name: 'ENVIRONMENT', choices: ['dev', 'staging', 'production'], description: 'Среда развертывания')
        booleanParam(name: 'RUN_TESTS', defaultValue: true, description: 'Запускать тесты')
        string(name: 'DOCKER_HUB_USER', defaultValue: 'f1led', description: 'Ваш Docker Hub username')
    }
    
    environment {
        DOCKER_IMAGE = "${params.DOCKER_HUB_USER}/student-app:${env.BUILD_NUMBER}-${params.ENVIRONMENT}"
        CONTAINER_NAME = "student-app-${params.ENVIRONMENT}"
        // Порты БЕЗ конфликтов с вашим списком (8080-9113)
        PORT = params.ENVIRONMENT == 'dev' ? '8200' : 
               params.ENVIRONMENT == 'staging' ? '8201' : '8202'
    }
    
    stages {
        stage('Checkout') {
            steps {
                echo '📥 Клонирование репозитория...'
                checkout scm
                script {
                    sh 'git config --global user.email "jenkins@local"'
                    sh 'git config --global user.name "Jenkins CI"'
                }
            }
        }
        
        stage('Tests') {
            when {
                expression { params.RUN_TESTS }
            }
            steps {
                echo '🧪 Настройка Python и запуск тестов...'
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                    python -m unittest test_app.py -v
                '''
            }
            post {
                success {
                    echo '✅ Все тесты пройдены успешно!'
                }
                failure {
                    echo '❌ Тесты завершились с ошибками'
                    error 'Pipeline stopped due to test failures'
                }
            }
        }
        
        stage('Build Docker Image') {
            steps {
                echo '🐳 Сборка Docker-образа...'
                script {
                    docker.build("${DOCKER_IMAGE}")
                }
            }
        }
        
        stage('Push to Docker Hub') {
            steps {
                echo '🚀 Публикация образа в Docker Hub...'
                script {
                    docker.withRegistry('', 'docker-hub-credentials') {
                        docker.image("${DOCKER_IMAGE}").push()
                        docker.image("${DOCKER_IMAGE}").push("${params.ENVIRONMENT}-latest")
                    }
                }
            }
        }
        
        stage('Deploy to Dev') {
            when { expression { params.ENVIRONMENT == 'dev' } }
            steps {
                echo "🚀 Развертывание в DEV (порт ${PORT})..."
                deployApp()
            }
        }
        
        stage('Deploy to Staging') {
            when { expression { params.ENVIRONMENT == 'staging' } }
            steps {
                echo "🚀 Развертывание в STAGING (порт ${PORT})..."
                deployApp()
            }
        }
        
        stage('Approve Production') {
            when { expression { params.ENVIRONMENT == 'production' } }
            steps {
                input message: "✅ Подтвердите развертывание в PRODUCTION?", 
                      ok: "Да, развернуть в PRODUCTION"
            }
        }
        
        stage('Deploy to Production') {
            when { expression { params.ENVIRONMENT == 'production' } }
            steps {
                echo "🚀 Развертывание в PRODUCTION (порт ${PORT})..."
                deployApp()
                tagRelease()
            }
        }
    }
    
    post {
        always {
            echo '🧹 Очистка рабочего пространства...'
            cleanWs()
        }
        success {
            echo "🎉 ПАЙПЛАЙН УСПЕШНО ВЫПОЛНЕН для среды: ${params.ENVIRONMENT}!"
            echo "🌐 Приложение доступно по: http://\$(hostname -I | awk '{print \$1}'):${PORT}"
        }
        failure {
            echo "❌ Пайплайн завершился с ошибкой для ${params.ENVIRONMENT}"
        }
    }
}

// Вспомогательные функции
def deployApp() {
    script {
        sh "docker rm -f ${CONTAINER_NAME} || true"
        sh """
            docker run -d \
                --name ${CONTAINER_NAME} \
                -p ${PORT}:5000 \
                -e STUDENT_NAME='${params.STUDENT_NAME}' \
                -e ENVIRONMENT='${params.ENVIRONMENT}' \
                -e BUILD_NUMBER='${BUILD_NUMBER}' \
                ${DOCKER_IMAGE}
        """
        echo "✅ Приложение запущено! http://\$(hostname -I | awk '{print \$1}'):${PORT}"
    }
}

def tagRelease() {
    script {
        echo '🏷️ Создание Git-тега для релиза...'
        def tagName = "v1.0.${env.BUILD_NUMBER}"
        sh """
            git tag -a ${tagName} -m "Release ${tagName} — ${params.ENVIRONMENT} (Jenkins)"
            git push origin ${tagName}
        """
        echo "✅ Git-тег ${tagName} создан и отправлен в репозиторий"
    }
}
