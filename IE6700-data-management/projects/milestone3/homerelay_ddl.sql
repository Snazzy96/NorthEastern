-- HomeRelay database, Milestone 3 (DADS 6700), Alexander Houston
-- Step 1: CREATE DATABASE + the 14 relations from the Milestone 2 relational model (Table 1),
-- with the CHECK and UNIQUE constraints and triggers planned in Milestone 2 Table 2.
-- Runs on MySQL 8.4. Parent tables are created before the tables that point to them.

DROP DATABASE IF EXISTS homerelay;
CREATE DATABASE homerelay;
USE homerelay;

-- Superclass for all three roles. Named APP_USER because USER is an SQL keyword.
CREATE TABLE APP_USER (
  UserID   INT          NOT NULL AUTO_INCREMENT,
  Name     VARCHAR(80)  NOT NULL,
  Phone    VARCHAR(20)  NOT NULL,
  Email    VARCHAR(120) NOT NULL,
  PRIMARY KEY (UserID),
  UNIQUE (Email)
);

-- Subclasses share the superclass key (one relation per class, overlapping roles allowed)
CREATE TABLE LANDLORD (
  UserID             INT           NOT NULL,
  SubscriptionStatus VARCHAR(10)   NOT NULL,
  SpendingLimit      DECIMAL(10,2) NULL,
  ApprovalRequired   BOOLEAN       NOT NULL,
  PRIMARY KEY (UserID),
  FOREIGN KEY (UserID) REFERENCES APP_USER (UserID),
  CHECK (SubscriptionStatus IN ('Trial', 'Active', 'PastDue', 'Cancelled')),
  CHECK (SpendingLimit > 0)
);

CREATE TABLE VENDOR (
  UserID     INT         NOT NULL,
  Trade      VARCHAR(20) NOT NULL,
  AfterHours BOOLEAN     NOT NULL,
  PRIMARY KEY (UserID),
  FOREIGN KEY (UserID) REFERENCES APP_USER (UserID),
  CHECK (Trade IN ('Plumbing', 'Electrical', 'HVAC', 'Appliance', 'General'))
);

CREATE TABLE PROPERTY (
  PropertyID   INT         NOT NULL AUTO_INCREMENT,
  LandlordID   INT         NOT NULL,
  PropertyName VARCHAR(60) NULL,
  Street       VARCHAR(80) NOT NULL,
  City         VARCHAR(40) NOT NULL,
  State        CHAR(2)     NOT NULL,
  Zip          CHAR(5)     NOT NULL,
  PRIMARY KEY (PropertyID),
  FOREIGN KEY (LandlordID) REFERENCES LANDLORD (UserID)
);

-- Weak entity type: UnitNumber is only unique within its property
CREATE TABLE UNIT (
  PropertyID INT         NOT NULL,
  UnitNumber VARCHAR(10) NOT NULL,
  QRCode     CHAR(9)     NOT NULL,
  Occupied   BOOLEAN     NOT NULL,
  PRIMARY KEY (PropertyID, UnitNumber),
  UNIQUE (QRCode),
  FOREIGN KEY (PropertyID) REFERENCES PROPERTY (PropertyID)
);

CREATE TABLE TENANT (
  UserID     INT         NOT NULL,
  PropertyID INT         NOT NULL,
  UnitNumber VARCHAR(10) NOT NULL,
  IsActive   BOOLEAN     NOT NULL,
  PRIMARY KEY (UserID),
  FOREIGN KEY (UserID) REFERENCES APP_USER (UserID),
  FOREIGN KEY (PropertyID, UnitNumber) REFERENCES UNIT (PropertyID, UnitNumber)
);

-- M:N WORKS_WITH, CallOrder is the landlord's own calling order
CREATE TABLE LANDLORD_VENDOR (
  LandlordID INT     NOT NULL,
  VendorID   INT     NOT NULL,
  CallOrder  TINYINT NOT NULL,
  PRIMARY KEY (LandlordID, VendorID),
  UNIQUE (LandlordID, CallOrder),
  FOREIGN KEY (LandlordID) REFERENCES LANDLORD (UserID),
  FOREIGN KEY (VendorID) REFERENCES VENDOR (UserID),
  CHECK (CallOrder >= 1)
);

-- M:N PREFERRED_AT
CREATE TABLE PREFERRED_VENDOR (
  PropertyID INT     NOT NULL,
  VendorID   INT     NOT NULL,
  Priority   TINYINT NOT NULL,
  PRIMARY KEY (PropertyID, VendorID),
  FOREIGN KEY (PropertyID) REFERENCES PROPERTY (PropertyID),
  FOREIGN KEY (VendorID) REFERENCES VENDOR (UserID),
  CHECK (Priority >= 1)
);

CREATE TABLE TICKET (
  TicketID         INT           NOT NULL AUTO_INCREMENT,
  PropertyID       INT           NOT NULL,
  UnitNumber       VARCHAR(10)   NOT NULL,
  TenantID         INT           NULL,
  AssignedVendorID INT           NULL,
  Description      VARCHAR(200)  NOT NULL,
  Trade            VARCHAR(20)   NOT NULL,
  Urgency          VARCHAR(10)   NOT NULL,
  Status           VARCHAR(12)   NOT NULL,
  EstLow           DECIMAL(10,2) NULL,
  EstHigh          DECIMAL(10,2) NULL,
  ReportedAt       DATETIME      NOT NULL,
  ResolvedAt       DATETIME      NULL,
  Rating           TINYINT       NULL,
  PRIMARY KEY (TicketID),
  FOREIGN KEY (PropertyID, UnitNumber) REFERENCES UNIT (PropertyID, UnitNumber),
  FOREIGN KEY (TenantID) REFERENCES TENANT (UserID),
  FOREIGN KEY (AssignedVendorID) REFERENCES VENDOR (UserID),
  CHECK (Trade IN ('Plumbing', 'Electrical', 'HVAC', 'Appliance', 'General')),
  CHECK (Urgency IN ('Emergency', 'High', 'Medium', 'Low')),
  CHECK (Status IN ('Open', 'Dispatching', 'Assigned', 'Resolved', 'Cancelled')),
  CHECK (EstLow > 0 AND EstHigh > 0),
  CHECK (EstLow <= EstHigh),
  CHECK (ResolvedAt >= ReportedAt),
  CHECK (Rating BETWEEN 1 AND 5)
);

-- Multi-valued Photos attribute
CREATE TABLE TICKET_PHOTO (
  TicketID INT          NOT NULL,
  PhotoURL VARCHAR(200) NOT NULL,
  PRIMARY KEY (TicketID, PhotoURL),
  FOREIGN KEY (TicketID) REFERENCES TICKET (TicketID)
);

-- Weak entity type: AttemptNo only means something within its ticket
CREATE TABLE DISPATCH_ATTEMPT (
  TicketID    INT         NOT NULL,
  AttemptNo   TINYINT     NOT NULL,
  VendorID    INT         NOT NULL,
  OfferedAt   DATETIME    NOT NULL,
  Response    VARCHAR(10) NULL,
  RespondedAt DATETIME    NULL,
  ShowedUp    BOOLEAN     NULL,
  PRIMARY KEY (TicketID, AttemptNo),
  FOREIGN KEY (TicketID) REFERENCES TICKET (TicketID),
  FOREIGN KEY (VendorID) REFERENCES VENDOR (UserID),
  CHECK (AttemptNo >= 1),
  CHECK (Response IN ('Accepted', 'Passed', 'NoReply')),
  CHECK (RespondedAt >= OfferedAt)
);

CREATE TABLE QUOTE (
  QuoteID     INT           NOT NULL AUTO_INCREMENT,
  TicketID    INT           NOT NULL,
  VendorID    INT           NOT NULL,
  QuoteAmount DECIMAL(10,2) NOT NULL,
  QuoteStatus VARCHAR(10)   NOT NULL,
  ExpiresOn   DATE          NULL,
  PRIMARY KEY (QuoteID),
  FOREIGN KEY (TicketID) REFERENCES TICKET (TicketID),
  FOREIGN KEY (VendorID) REFERENCES VENDOR (UserID),
  CHECK (QuoteAmount > 0),
  CHECK (QuoteStatus IN ('Pending', 'Approved', 'Rejected', 'Expired'))
);

-- Multi-valued composite LineItems attribute, LineNo lets two identical lines both exist
CREATE TABLE QUOTE_LINE_ITEM (
  QuoteID         INT           NOT NULL,
  LineNo          TINYINT       NOT NULL,
  ItemDescription VARCHAR(100)  NOT NULL,
  LineAmount      DECIMAL(10,2) NOT NULL,
  PRIMARY KEY (QuoteID, LineNo),
  FOREIGN KEY (QuoteID) REFERENCES QUOTE (QuoteID),
  CHECK (LineAmount > 0)
);

CREATE TABLE INVOICE (
  InvoiceID     INT           NOT NULL AUTO_INCREMENT,
  TicketID      INT           NOT NULL,
  VendorID      INT           NOT NULL,
  InvoiceAmount DECIMAL(10,2) NOT NULL,
  InvoiceDate   DATE          NOT NULL,
  InvoiceStatus VARCHAR(10)   NOT NULL,
  PRIMARY KEY (InvoiceID),
  FOREIGN KEY (TicketID) REFERENCES TICKET (TicketID),
  FOREIGN KEY (VendorID) REFERENCES VENDOR (UserID),
  CHECK (InvoiceAmount > 0),
  CHECK (InvoiceStatus IN ('Pending', 'Approved', 'Paid', 'Disputed'))
);

-- Triggers for Milestone 2 Table 2 rules 3 to 6 (rules that compare two paths through the model)
DELIMITER //

-- Rule 3: a reporting tenant must live in the ticket's unit
-- Rule 5: a ticket can only be assigned to a vendor who accepted one of its attempts
CREATE TRIGGER trg_ticket_before_insert
BEFORE INSERT ON TICKET
FOR EACH ROW
BEGIN
  IF NEW.TenantID IS NOT NULL AND NOT EXISTS
     (SELECT * FROM TENANT T
      WHERE T.UserID = NEW.TenantID
        AND T.PropertyID = NEW.PropertyID
        AND T.UnitNumber = NEW.UnitNumber) THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Rule 3: the reporting tenant does not live in this unit';
  END IF;
  IF NEW.AssignedVendorID IS NOT NULL THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Rule 5: a new ticket has no accepted attempt yet, so it cannot be assigned';
  END IF;
END //

CREATE TRIGGER trg_ticket_before_update
BEFORE UPDATE ON TICKET
FOR EACH ROW
BEGIN
  IF NEW.TenantID IS NOT NULL AND NOT EXISTS
     (SELECT * FROM TENANT T
      WHERE T.UserID = NEW.TenantID
        AND T.PropertyID = NEW.PropertyID
        AND T.UnitNumber = NEW.UnitNumber) THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Rule 3: the reporting tenant does not live in this unit';
  END IF;
  IF NEW.AssignedVendorID IS NOT NULL AND NOT EXISTS
     (SELECT * FROM DISPATCH_ATTEMPT D
      WHERE D.TicketID = NEW.TicketID
        AND D.VendorID = NEW.AssignedVendorID
        AND D.Response = 'Accepted') THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Rule 5: the assigned vendor has not accepted this ticket';
  END IF;
END //

-- Rule 4: a ticket is only offered to vendors on that landlord's list
-- Rule 5: only one attempt per ticket can be accepted
CREATE TRIGGER trg_attempt_before_insert
BEFORE INSERT ON DISPATCH_ATTEMPT
FOR EACH ROW
BEGIN
  IF NOT EXISTS
     (SELECT * FROM TICKET T
      JOIN PROPERTY P ON P.PropertyID = T.PropertyID
      JOIN LANDLORD_VENDOR LV ON LV.LandlordID = P.LandlordID
      WHERE T.TicketID = NEW.TicketID
        AND LV.VendorID = NEW.VendorID) THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Rule 4: this vendor is not on the landlord''s list';
  END IF;
  IF NEW.Response = 'Accepted' AND EXISTS
     (SELECT * FROM DISPATCH_ATTEMPT D
      WHERE D.TicketID = NEW.TicketID
        AND D.Response = 'Accepted') THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Rule 5: this ticket already has an accepted attempt';
  END IF;
END //

CREATE TRIGGER trg_attempt_before_update
BEFORE UPDATE ON DISPATCH_ATTEMPT
FOR EACH ROW
BEGIN
  IF NEW.Response = 'Accepted' AND EXISTS
     (SELECT * FROM DISPATCH_ATTEMPT D
      WHERE D.TicketID = NEW.TicketID
        AND D.AttemptNo <> NEW.AttemptNo
        AND D.Response = 'Accepted') THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Rule 5: this ticket already has an accepted attempt';
  END IF;
END //

-- Rule 6: an invoice must come from the ticket's assigned vendor
CREATE TRIGGER trg_invoice_before_insert
BEFORE INSERT ON INVOICE
FOR EACH ROW
BEGIN
  IF NOT EXISTS
     (SELECT * FROM TICKET T
      WHERE T.TicketID = NEW.TicketID
        AND T.AssignedVendorID = NEW.VendorID) THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Rule 6: only the assigned vendor can invoice this ticket';
  END IF;
END //

DELIMITER ;

-- Read-only account for the Python application (Step 4)
DROP USER IF EXISTS 'homerelay_app'@'localhost';
CREATE USER 'homerelay_app'@'localhost' IDENTIFIED BY 'HomeRelay#M3';
GRANT SELECT ON homerelay.* TO 'homerelay_app'@'localhost';
