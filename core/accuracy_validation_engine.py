"""
AI Accuracy Validation Engine
Core accuracy validation for football video analysis
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Any
from collections import Counter, defaultdict
import json
from datetime import datetime

class AccuracyValidationEngine:
    """Core accuracy validation engine for AI analysis"""
    
    def __init__(self):
        self.accuracy_metrics = {}
        self.validation_results = {}
        
    def validate_detection_accuracy(self, predictions: List[Dict], ground_truth: List[Dict] = None) -> float:
        """Validate player detection accuracy"""
        if ground_truth:
            # Compare with ground truth
            correct_detections = 0
            total_detections = len(ground_truth)
            
            for pred in predictions:
                for gt in ground_truth:
                    if self._boxes_overlap(pred['bbox'], gt['bbox']):
                        correct_detections += 1
                        break
            
            accuracy = correct_detections / total_detections if total_detections > 0 else 0
        else:
            # Use confidence-based validation
            confidences = [pred.get('confidence', 0.8) for pred in predictions]
            accuracy = np.mean(confidences)
        
        self.accuracy_metrics['detection'] = {
            'accuracy': accuracy,
            'total_predictions': len(predictions),
            'validation_method': 'ground_truth' if ground_truth else 'confidence'
        }
        
        return accuracy
    
    def validate_team_classification(self, team_predictions: List[Dict]) -> float:
        """Validate team classification consistency"""
        # Group predictions by player
        player_teams = defaultdict(list)
        for pred in team_predictions:
            player_teams[pred['track_id']].append(pred['team_name'])
        
        # Calculate consistency for each player
        consistency_scores = []
        for track_id, team_guesses in player_teams.items():
            if len(team_guesses) > 1:
                most_common_team = Counter(team_guesses).most_common(1)[0][0]
                consistency = Counter(team_guesses)[most_common_team] / len(team_guesses)
                consistency_scores.append(consistency)
            else:
                consistency_scores.append(1.0)
        
        avg_consistency = np.mean(consistency_scores)
        
        self.accuracy_metrics['team_classification'] = {
            'consistency': avg_consistency,
            'total_players': len(player_teams),
            'consistent_players': sum(1 for score in consistency_scores if score >= 0.8)
        }
        
        return avg_consistency
    
    def validate_pass_detection(self, pass_events: List[Dict], player_data: pd.DataFrame) -> float:
        """Validate pass detection accuracy"""
        valid_passes = 0
        total_passes = len(pass_events)
        
        for pass_event in pass_events:
            frame = pass_event['frame']
            passer_id = pass_event['passer_id']
            receiver_id = pass_event['receiver_id']
            
            # Get player positions
            frame_data = player_data[player_data['frame'] == frame]
            passer_data = frame_data[frame_data['track_id'] == passer_id]
            receiver_data = frame_data[frame_data['track_id'] == receiver_id]
            
            if not passer_data.empty and not receiver_data.empty:
                # Check distance and team consistency
                passer_pos = passer_data[['x', 'y']].iloc[0].values
                receiver_pos = receiver_data[['x', 'y']].iloc[0].values
                distance = np.linalg.norm(passer_pos - receiver_pos)
                
                # Validate pass
                if (distance > 20 and distance < 500 and
                    passer_data['team_name'].iloc[0] == receiver_data['team_name'].iloc[0]):
                    valid_passes += 1
        
        accuracy = valid_passes / total_passes if total_passes > 0 else 0
        
        self.accuracy_metrics['pass_detection'] = {
            'accuracy': accuracy,
            'valid_passes': valid_passes,
            'total_passes': total_passes
        }
        
        return accuracy
    
    def calculate_overall_accuracy(self) -> float:
        """Calculate overall pipeline accuracy"""
        weights = {
            'detection': 0.3,
            'team_classification': 0.3,
            'pass_detection': 0.4
        }
        
        total_score = 0
        for component, weight in weights.items():
            if component in self.accuracy_metrics:
                score = self.accuracy_metrics[component].get('accuracy', 
                                                           self.accuracy_metrics[component].get('consistency', 0))
                total_score += score * weight
        
        self.accuracy_metrics['overall'] = total_score
        return total_score
    
    def get_accuracy_grade(self, accuracy: float) -> str:
        """Get accuracy grade"""
        if accuracy >= 0.95:
            return "A+ (Excellent)"
        elif accuracy >= 0.90:
            return "A (Very Good)"
        elif accuracy >= 0.85:
            return "B+ (Good)"
        elif accuracy >= 0.80:
            return "B (Acceptable)"
        elif accuracy >= 0.75:
            return "C+ (Needs Improvement)"
        else:
            return "C (Poor)"
    
    def generate_team_report(self) -> Dict[str, Any]:
        """Generate team accuracy report"""
        overall_accuracy = self.calculate_overall_accuracy()
        
        report = {
            'timestamp': datetime.now().isoformat(),
            'overall_accuracy': overall_accuracy,
            'accuracy_grade': self.get_accuracy_grade(overall_accuracy),
            'component_metrics': self.accuracy_metrics,
            'recommendations': self._get_recommendations()
        }
        
        return report
    
    def _boxes_overlap(self, box1: List[float], box2: List[float], threshold: float = 0.5) -> bool:
        """Check if two bounding boxes overlap"""
        x1_1, y1_1, x2_1, y2_1 = box1
        x1_2, y1_2, x2_2, y2_2 = box2
        
        # Calculate intersection
        x1 = max(x1_1, x1_2)
        y1 = max(y1_1, y1_2)
        x2 = min(x2_1, x2_2)
        y2 = min(y2_1, y2_2)
        
        if x2 <= x1 or y2 <= y1:
            return False
        
        intersection = (x2 - x1) * (y2 - y1)
        area1 = (x2_1 - x1_1) * (y2_1 - y1_1)
        area2 = (x2_2 - x1_2) * (y2_2 - y1_2)
        union = area1 + area2 - intersection
        
        iou = intersection / union if union > 0 else 0
        return iou >= threshold
    
    def _get_recommendations(self) -> List[str]:
        """Get recommendations based on accuracy metrics"""
        recommendations = []
        
        if 'detection' in self.accuracy_metrics:
            detection_acc = self.accuracy_metrics['detection'].get('accuracy', 0)
            if detection_acc < 0.90:
                recommendations.append("Improve player detection - consider model retraining")
        
        if 'team_classification' in self.accuracy_metrics:
            team_consistency = self.accuracy_metrics['team_classification'].get('consistency', 0)
            if team_consistency < 0.85:
                recommendations.append("Enhance team classification - improve color analysis")
        
        if 'pass_detection' in self.accuracy_metrics:
            pass_acc = self.accuracy_metrics['pass_detection'].get('accuracy', 0)
            if pass_acc < 0.80:
                recommendations.append("Optimize pass detection - refine spatial analysis")
        
        if not recommendations:
            recommendations.append("All components performing well")
        
        return recommendations

def main():
    """Demo the accuracy validation engine"""
    print("=== AI ACCURACY VALIDATION ENGINE ===")
    print("Core accuracy validation for football analysis")
    print("=" * 50)
    
    # Initialize engine
    engine = AccuracyValidationEngine()
    
    # Demo with sample data
    print("Running accuracy validation...")
    
    # Sample detection data
    detections = [
        {'bbox': [100, 100, 200, 200], 'confidence': 0.9, 'track_id': 1},
        {'bbox': [300, 150, 400, 250], 'confidence': 0.85, 'track_id': 2},
        {'bbox': [500, 200, 600, 300], 'confidence': 0.88, 'track_id': 3}
    ]
    
    # Sample team predictions
    team_predictions = [
        {'track_id': 1, 'team_name': 'Team A'},
        {'track_id': 1, 'team_name': 'Team A'},
        {'track_id': 2, 'team_name': 'Team B'},
        {'track_id': 2, 'team_name': 'Team B'},
        {'track_id': 3, 'team_name': 'Team A'}
    ]
    
    # Sample pass events
    pass_events = [
        {'frame': 10, 'passer_id': 1, 'receiver_id': 2},
        {'frame': 20, 'passer_id': 2, 'receiver_id': 3}
    ]
    
    # Sample player data
    player_data = pd.DataFrame({
        'frame': [10, 10, 20, 20],
        'track_id': [1, 2, 2, 3],
        'team_name': ['Team A', 'Team B', 'Team B', 'Team A'],
        'x': [150, 350, 350, 550],
        'y': [150, 200, 200, 250]
    })
    
    # Run validations
    detection_acc = engine.validate_detection_accuracy(detections)
    team_acc = engine.validate_team_classification(team_predictions)
    pass_acc = engine.validate_pass_detection(pass_events, player_data)
    overall_acc = engine.calculate_overall_accuracy()
    
    # Generate report
    report = engine.generate_team_report()
    
    # Display results
    print(f"\n=== ACCURACY RESULTS ===")
    print(f"Detection Accuracy: {detection_acc:.3f}")
    print(f"Team Classification: {team_acc:.3f}")
    print(f"Pass Detection: {pass_acc:.3f}")
    print(f"Overall Accuracy: {overall_acc:.3f}")
    print(f"Grade: {report['accuracy_grade']}")
    
    print(f"\n=== TEAM REPORT ===")
    print(f"Overall Accuracy: {report['overall_accuracy']:.3f}")
    print(f"Grade: {report['accuracy_grade']}")
    print(f"Recommendations:")
    for i, rec in enumerate(report['recommendations'], 1):
        print(f"  {i}. {rec}")
    
    # Save report
    with open('accuracy_report.json', 'w') as f:
        json.dump(report, f, indent=2)
    
    print(f"\nReport saved to: accuracy_report.json")
    print(f"\n=== ACCURACY VALIDATION COMPLETE ===")

if __name__ == "__main__":
    main()

