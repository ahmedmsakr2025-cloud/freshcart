pipeline {
    agent any

    stages {
        stage('Checkout & Verify AWS Creds') {
            steps {
                withCredentials([[
                    $class: 'AmazonWebServicesCredentialsBinding',
                    credentialsId: 'aws-contractor-creds',
                    accessKeyVariable: 'AWS_ACCESS_KEY_ID',
                    secretKeyVariable: 'AWS_SECRET_ACCESS_KEY'
                ]]) {
                    sh 'echo "GitHub checkout succeeded and AWS credentials are loaded"'
                }
            }
        }
    }
}
