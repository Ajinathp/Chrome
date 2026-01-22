pipeline {
    agent any

    stages {
        stage('Check Python') {
            steps {
                bat 'python --version'
            }
        }

        stage('Run Python Script') {
            steps {
                bat 'python D:\\CMS\\Chrome\\open_chrome.py'
                // OR this also works:
                // bat 'python D:/CMS/Chrome/open_chrome.py'
            }
        }
    }
}
