pipeline {
    agent { label 'vm-devops-uae-03' }

    environment {
        VIRTUAL_ENV = 'env'
        GIT_URL = 'https://github.com/HN-DevOps/QA-Automation-Scripts.git'
        BRANCH = 'main'
        PATH = "/home/azureuser/allure/allure-2.17.3/bin:$PATH"
    }

    stages {
        stage('Get code from Git') {
            steps {
                withCredentials([string(credentialsId: 'github-token', variable: 'GITHUB_TOKEN')]) {
                    sh 'rm -rf QA-Automation-Scripts'
                    sh 'git clone https://${GITHUB_TOKEN}@github.com/HN-DevOps/QA-Automation-Scripts.git -b ${BRANCH}'
                }
            }
        }

        stage('Setup Environment') {
            steps {
                sh """
                cd QA-Automation-Scripts/FMS
                python3 -m venv ${VIRTUAL_ENV}
                . ./${VIRTUAL_ENV}/bin/activate
                rm -rf ~/.wdm/drivers/chromedriver/
                """
            }
        }

        stage('Install Dependencies') {
            steps {
                sh """
                cd QA-Automation-Scripts/FMS
                . ./${VIRTUAL_ENV}/bin/activate
                python3 -m pip install --upgrade pip
                pip install -r requirements.txt
                """
            }
        }

        stage('Install Allure') {
            steps {
                sh """
                mkdir -p /home/azureuser/allure
                wget -qO- https://github.com/allure-framework/allure2/releases/download/2.17.3/allure-2.17.3.tgz | tar -xz -C /home/azureuser/allure
                export PATH=\$PATH:/home/azureuser/allure/allure-2.17.3/bin
                """
            }
        }

        stage('Run Tests') {
            steps {
                script {
                    try {
                        sh """
                        cd QA-Automation-Scripts/FMS
                        . ./${VIRTUAL_ENV}/bin/activate
                        mkdir -p reports
                        Xvfb :99 -ac &
                        export DISPLAY=:99
                        pytest tests --junitxml=reports/results.xml --alluredir=reports/allure-results
                        echo "Contents of reports directory:"
                        ls -R reports
                        """
                    } catch (Exception e) {
                        echo 'Tests failed but proceeding to generate report.'
                    }
                }
            }
        }
    }

    post {
        always {
            script {
                try {
                    sh """
                    cd QA-Automation-Scripts/FMS
                    /home/azureuser/allure/allure-2.17.3/bin/allure generate reports/allure-results --clean -o reports/allure-report
                    echo "Contents of allure-report directory:"
                    ls -R reports/allure-report
                    """
                } catch (Exception e) {
                    echo 'Failed to generate Allure report.'
                }
            }

            script {
                try {
                    allure([
                        includeProperties: false,
                        jdk: '',
                        properties: [],
                        reportBuildPolicy: 'ALWAYS',
                        results: [[path: 'QA-Automation-Scripts/FMS/reports/allure-results']]
                    ])
                } catch (Exception e) {
                    echo 'Failed to publish Allure report.'
                }
            }

            archiveArtifacts artifacts: 'QA-Automation-Scripts/FMS/reports/**/*.html, QA-Automation-Scripts/seleniumProject/reports/**/*.xml, QA-Automation-Scripts/seleniumProject/reports/allure-report/**', allowEmptyArchive: true
            junit 'QA-Automation-Scripts/seleniumProject/reports/results.xml'
        }

        success {
            echo 'All tests passed!'
        }

        failure {
            echo 'One or more tests failed.'
        }
    }
