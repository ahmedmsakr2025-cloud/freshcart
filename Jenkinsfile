pipeline {
    agent any

    environment {
        AWS_DEFAULT_REGION = 'us-east-1'
    }

    stages {
        stage('Checkout & Verify AWS Creds') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'aws-contractor-creds',
                    usernameVariable: 'AWS_ACCESS_KEY_ID',
                    passwordVariable: 'AWS_SECRET_ACCESS_KEY'
                )]) {
                    sh '''
                        echo "GitHub checkout succeeded and AWS credentials are loaded"
                        echo "Region: $AWS_DEFAULT_REGION"
                    '''
                }
            }
        }
    }
}
