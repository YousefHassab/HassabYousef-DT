import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { DeliveryService } from '../../services/delivery.service';

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './dashboard.component.html',
  styleUrls: ['./dashboard.component.css']
})
export class DashboardComponent implements OnInit {
  deliveries: any[] = [];
  newDelivery = { tracking_code: '', recipient: '', address: '', timeslot: '', priority: 'LOW' };

  constructor(private ds: DeliveryService) {}

  ngOnInit() { this.load(); }
  load() { this.ds.getDeliveries().subscribe(d => this.deliveries = d); }
  save() { 
    this.ds.addDelivery(this.newDelivery).subscribe(() => { 
      this.load(); 
      this.newDelivery = { tracking_code: '', recipient: '', address: '', timeslot: '', priority: 'LOW' };
    }); 
  }
  changeStatus(id: number, status: string) {
    this.ds.updateStatus(id, status).subscribe(() => this.load());
  }
}
