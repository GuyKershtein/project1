pipeline {
  agent any
  options { skipDefaultCheckout() }

  environment {
    IMAGE = "kershteinguy/flask-app"
    TAG   = "${env.BUILD_NUMBER}"
  }

  stages {
    stage('Code Checkout') {
      steps {
        git branch: 'main', url: 'https://github.com/GuyKershtein/project1.git'
      }
    }

    stage('Docker Build+Tag') {
      steps {
        sh '''
          docker build --build-arg VERSION=$TAG -t $IMAGE:$TAG .
          docker tag $IMAGE:$TAG $IMAGE:latest
        '''
      }
    }

    stage('Docker Push') {
      steps {
        withCredentials([usernamePassword(credentialsId: 'dockerhub',
                         usernameVariable: 'DH_USER', passwordVariable: 'DH_TOKEN')]) {
          sh '''
            echo "$DH_TOKEN" | docker login -u "$DH_USER" --password-stdin
            docker push $IMAGE:$TAG
            docker push $IMAGE:latest
            docker logout
          '''
        }
      }
    }

    stage('Deploy (k8s deployment)') {
      steps {
        withCredentials([file(credentialsId: 'kubeconfig-learn', variable: 'KUBECONFIG')]) {
          sh '''
            sed "s#IMAGE_PLACEHOLDER#$IMAGE:$TAG#" deployment.yaml | kubectl apply -f -
            kubectl rollout status deployment/flask-app --timeout=120s
          '''
        }
      }
    }
  }

  post {
    success { echo "Deployed ${IMAGE}:${TAG}" }
    failure { echo "Pipeline failed - check the red stage" }
  }
}
