pipeline {
    agent any
    
    stages {
        stage('Checkout') {
            steps {
                echo '=== Descargando código del repositorio ==='
                checkout scm
            }
        }
        
        stage('Build') {
            steps {
                echo '=== Preparando entorno virtual ==='
                sh 'python3 -m venv venv'
                sh '. venv/bin/activate && pip install --upgrade pip'
                sh '. venv/bin/activate && pip install -r requirements.txt'
            }
        }
        
        stage('Test') {
            steps {
                echo '=== Ejecutando pruebas unitarias ==='
                sh '. venv/bin/activate && python3 -m pytest -v'
            }
        }
        
        stage('Deploy') {
            steps {
                echo '=== Simulando despliegue ==='
                sh '. venv/bin/activate && python3 app.py'
                echo '✅ Despliegue simulado completado exitosamente'
            }
        }
    }
    
    post {
        success {
            echo '🎉 Pipeline completado exitosamente!'
        }
        failure {
            echo '❌ El pipeline falló. Revisa los logs.'
        }
        always {
            echo '🧹 Limpiando entorno...'
            sh 'rm -rf venv'
        }
    }
}
