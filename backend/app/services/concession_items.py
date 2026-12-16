from sqlalchemy.orm import Session
from db.models.concession_items import ConcessionItem

def create_concession_item(db: Session, data) -> ConcessionItem:
    concession_item = ConcessionItem(
        item_name=data.item_name,
        category=data.category,
        price = data.price,
        cost = data.cost,
        stock_quantity = data.stock_quantity
    )
    
    db.add(concession_item)
    db.commit()
    db.refresh(concession_item)
    return concession_item
    

